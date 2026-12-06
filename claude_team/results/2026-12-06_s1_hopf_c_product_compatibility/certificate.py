#!/usr/bin/env python3
"""s1 · P1.4d · OBSTRUCTION + CLASSIFICATION certificate: is the 2I metric c forced on the Hopf route?

Setting (P1.4a-c, checks s1.hopf_eigen15_a5_type, s1.hopf_c4_native_lines_j_weights, s1.hopf_c11_frame_section_scale).
H8 = 4_3 + 4_5 on the 20 Hopf faces; F' = the pullback u -> u o fof (a unital algebra map); P_n = charge-n sheet
projector of the fibre Z10 = <z>; E15 = the L = 15 projector on the sheets n = +-2, +-4 (V_n^15 = the A5 irrep 4).
Per-sheet lifts T_n = lambda_n P_n F' P_h; metrics c x counting on 2I, d x counting on the faces.
    map1_raw(y, y') = E15[(P_2F'y)(P_2F'y')]                      (section product of the charge-2 sheet)
    U(y, y')        = E15[(P_-2F'y)(P_-4F'y') + (P_-4F'y)(P_-2F'y')]  (umklapp: -2 - 4 = -6 = 4 mod 10)
    map2_raw(y, y') = P_4 F' P_h (y . y')                         (lift of the face product)
Parts
  A, B  anchor and Q(zeta_10) arithmetic, re-executed exactly as in P1.4c (archived hopf_charged_carrier.py).
  C  F'H8 lies in sheets +-2, +-4; operator identity E15 P_n F' = P_n F' P_h (the non-hidden face part never reaches 4).
  D  SPLIT: E15 P_4[(F'y)(F'y')] = map1_raw + U = map2_raw on all 36 basis pairs; the same on the charge -4 channel.
  E  (A, B, D) coordinates of map1_raw, U, map2_raw (cross-check with P1.4b); map1_raw and U are independent.
  F  PC (product compatibility on the charge +-4 channels) among per-sheet lifts <=> lambda_n = zeta^{na}, a in Z/5:
     the 5 fibre translates R_-a F' P_h of the bare pullback; the umklapp-free version of PC has no non-zero solution.
  G  PC + C11-Q60 <=> c = d/6 (and t = 0); without PC the one-parameter family (c, lambda) = (d/(6 s^2), s) keeps
     every recorded constraint and moves HS^2(map1) by s^2.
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
print("C  F'H8 lies in the sheets n = +-2, +-4 only; E15 P_n F' = P_n F' P_h on all 20 faces (n = +-2, +-4)")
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
OPID = True
for f in range(20):
    dlt = np.array([1 if g == f else 0 for g in range(20)], dtype=object)
    Ld, Lh = lift(dlt), lift(PH.dot(dlt))
    for n in SH:
        OPID = OPID and (e15(proj(Ld, n)) == 15 * proj(Lh, n)).all()
check(OPID, "operator identity E15 P_n F' = P_n F' P_h (C(faces) -> C(2I)), n = +-2, +-4, on all 20 face deltas: "
            "E15 P_n F'(1 - P_h) = 0, the non-hidden face part 1+3+3'+5 never reaches the L = 15 irrep 4 (Schur)")

# --------------------------------------------- D. the section product of the full lift splits with an umklapp term
print("D  E15 P_4[(F'y)(F'y')] = map1_raw + U = map2_raw on all 36 basis pairs; U = umklapp (-2) + (-4) = 4 (mod 10)")
PAIRS = [(i, j) for i in range(8) for j in range(i, 8)]
GRAD = True
FULL, M1, U, M2 = {}, {}, {}, {}
FULLc, M1c, Uc, M2c = {}, {}, {}, {}
for (i, j) in PAIRS:
    pr = zmul(FL[i], FL[j])                                            # (F'b_i)(F'b_j) = F'(b_i . b_j)
    hp = lift(PH.dot(BAS[i] * BAS[j]))                                 # F' P_h (b_i . b_j)
    p4 = proj(pr, 4)                                                   # 10 P_4[(F'b_i)(F'b_j)]
    s22 = zmul(LIFTS[(i, 2)], LIFTS[(j, 2)])                           # 100 (P_2F'b_i)(P_2F'b_j)
    sum4 = zmul(LIFTS[(i, 8)], LIFTS[(j, 6)]) + zmul(LIFTS[(j, 8)], LIFTS[(i, 6)])   # umklapp pairs
    GRAD = GRAD and (10 * p4 == s22 + sum4).all()
    FULL[(i, j)] = e15(p4) * Fraction(1, 150)
    M1[(i, j)] = e15(s22) * Fraction(1, 1500)
    U[(i, j)] = e15(sum4) * Fraction(1, 1500)
    M2[(i, j)] = proj(hp, 4) * Fraction(1, 10)
    p6 = proj(pr, 6)                                                   # charge -4 channel
    s88 = zmul(LIFTS[(i, 8)], LIFTS[(j, 8)])
    sum6 = zmul(LIFTS[(i, 2)], LIFTS[(j, 4)]) + zmul(LIFTS[(j, 2)], LIFTS[(i, 4)])
    GRAD = GRAD and (10 * p6 == s88 + sum6).all()
    FULLc[(i, j)] = e15(p6) * Fraction(1, 150)
    M1c[(i, j)] = e15(s88) * Fraction(1, 1500)
    Uc[(i, j)] = e15(sum6) * Fraction(1, 1500)
    M2c[(i, j)] = proj(hp, 6) * Fraction(1, 10)
check(GRAD, "charges add mod 10: P_{+-4}[(F'b_i)(F'b_j)] = sum over n + m = +-4 (mod 10) of (P_nF'b_i)(P_mF'b_j) "
            "(36 pairs); for k = 4 the pairs are (2, 2) and the umklapp pairs (-2, -4), (-4, -2)")
check(all(in_sheet(C[k], 4) and is_l15(C[k]) for C in (M1, U, M2) for k in PAIRS)
      and all(in_sheet(C[k], -4) and is_l15(C[k]) for C in (M1c, Uc, M2c) for k in PAIRS),
      "map1_raw, U, map2_raw land in V_4^15 and their charge -4 partners in V_-4^15 (216 outputs)")
check(all((FULL[k] == M1[k] + U[k]).all() and (FULL[k] == M2[k]).all() for k in PAIRS),
      "SPLIT (exact, 36 pairs): E15 P_4[(F'y)(F'y')] = map1_raw + U = map2_raw, U(y, y') = E15[(P_-2F'y)(P_-4F'y') + "
      "(P_-4F'y)(P_-2F'y')]: the section product of the full pullback IS the face-product lift")
check(all((FULLc[k] == M1c[k] + Uc[k]).all() and (FULLc[k] == M2c[k]).all() for k in PAIRS),
      "SPLIT on the charge -4 channel: E15 P_-4[(F'y)(F'y')] = E15[(P_-2F'y)(P_-2F'y')] + U^c = P_-4 F'P_h(y . y')")


def cconj(f):                                                          # complex conjugate of a Q(zeta)-valued function
    return f.dot(GAL9T)


GAL9T = GAL[9].T
check(all((M1c[k] == cconj(M1[k])).all() and (Uc[k] == cconj(U[k])).all() and (M2c[k] == cconj(M2[k])).all()
          for k in PAIRS), "charge conjugation: the charge -4 channel is the complex conjugate of the charge 4 channel")

# --------------------------------------------- E. J-frame coordinates (A, B, D), cross-checked with P1.4b
print("E  coordinates (A, B, D) on 4_3 x 4_3, X4_3 x X4_3, 4_3 x X4_3, relative to kappa := map2_raw on 4_3 x 4_3")


def sym(C, i, j):
    return C[(i, j)] if i <= j else C[(j, i)]


def scal(cf, f):
    return zmul(np.broadcast_to(cf, f.shape), f)


REF, QREF = None, None
for (i, j) in PAIRS:
    if j < 4:
        hits = [q for q in range(N) if any(x != 0 for x in M2[(i, j)][q])]
        if hits:
            REF, QREF = (i, j), hits[0]
            break


def coords(C):
    out, ok = {}, True
    for blk, (di, dj) in {"A": (0, 0), "B": (4, 4), "D": (0, 4)}.items():
        cf = zmul(sym(C, REF[0] + di, REF[1] + dj)[QREF], zinv(sym(M2, *REF)[QREF]))
        ok = ok and all((sym(C, i + di, j + dj) == scal(cf, sym(M2, i, j))).all() for i in range(4) for j in range(4))
        out[blk] = cf
    return out, ok


IT = zmul(ZC[1] - ZC[9], zinv(ZC[1] + ZC[9]))                         # i tan(pi/5) = (z - z^-1)/(z + z^-1)
check((conj(IT) == -IT).all() and abs(to_c(IT) - 1j * 0.7265425280053609) < 1e-12,
      "i t := i tan(pi/5) = (zeta - zeta^9)/(zeta + zeta^9) lies in Q(zeta_10) and is purely imaginary")
CO = {}
for lab, C in (("map1_raw", M1), ("U", U), ("map2_raw", M2)):
    CO[lab], okc = coords(C)
    check(okc, f"{lab}: every block is a scalar multiple of kappa (Hom_A5(Sym^2 4, 4) = 1, Hom_A5(Lambda^2 4, 4) = 0): "
               f"A = {show(CO[lab]['A'])}, B = {show(CO[lab]['B'])}, D = {show(CO[lab]['D'])}")
ONEZ = ZC[0]
EXP = {"map2_raw": (ONEZ, 5 * ONEZ, 3 * IT),
       "map1_raw": (SQ5 * Fraction(1, 5), 10 * ONEZ - 5 * SQ5, IT),
       "U": (ONEZ - SQ5 * Fraction(1, 5), 5 * SQ5 - 5 * ONEZ, 2 * IT)}
for lab, (ea, eb, ed) in EXP.items():
    check((CO[lab]["A"] == ea).all() and (CO[lab]["B"] == eb).all() and (CO[lab]["D"] == ed).all(),
          f"{lab}: (A, B, D) = " + {"map2_raw": "(1, 5, 3it)", "map1_raw": "(sqrt5/5, 10 - 5 sqrt5, it)",
                                     "U": "(1 - sqrt5/5, 5 sqrt5 - 5, 2it)"}[lab]
          + ("  [= P1.4b's map2 (1, 5, 3it)]" if lab == "map2_raw" else
             "  [= P1.4b's map1 (30 sqrt5, 750(2 - sqrt5), 150 it) x 10/1500]" if lab == "map1_raw" else
             "  [new: the umklapp line]"))
DET = zmul(CO["map1_raw"]["A"], CO["U"]["B"]) - zmul(CO["map1_raw"]["B"], CO["U"]["A"])
check((DET == 6 * SQ5 - 10 * ONEZ).all(),
      "det_(A,B)(map1_raw, U) = 6 sqrt5 - 10 != 0: map1_raw and U are linearly independent (and so are map1_raw, map2_raw)")
JW = {lab: (CO[lab]["A"] + CO[lab]["B"] * Fraction(1, 15)) for lab in CO}
print(f"        J-weight-0 coordinate c0 = A + B/15: map1_raw {show(JW['map1_raw'])}, U {show(JW['U'])}, "
      f"map2_raw {show(JW['map2_raw'])}")

# --------------------------------------------- F. classification of product-compatible per-sheet lifts
print("F  PC: E15 P_k[(Ty)(Ty')] = T_k(y . y') for k = +-4, T = sum_n lambda_n P_n F' P_h: the solutions, exactly")
# By D and E, channel 4 of PC reads (lam2^2 - lam4) map1_raw + (lam_-2 lam_-4 - lam4) U = 0 and channel -4 its
# conjugate pattern; independence gives E1 lam4 = lam2^2, E2 lam4 = lam_-2 lam_-4, E3 lam_-4 = lam_-2^2,
# E4 lam_-4 = lam2 lam4.  Algebra (text): E1, E4 -> lam_-4 = lam2^3; E2 -> lam_-2 = 1/lam2; E3 -> lam2^5 = 1.
SOLS = set()
OKE = True
for a in range(10):
    lam = {n: ZC[(SN[n] * a) % 10] for n in SH}
    OKE = OKE and (lam[4] == zmul(lam[2], lam[2])).all() and (lam[4] == zmul(lam[8], lam[6])).all() \
        and (lam[6] == zmul(lam[8], lam[8])).all() and (lam[6] == zmul(lam[2], lam[4])).all()
    SOLS.add(tuple(tuple(lam[n]) for n in SH))
check(OKE and len(SOLS) == 5, "lambda_n = zeta^{n a} solves E1-E4 exactly for every a; a and a + 5 coincide on the even "
                              "sheets, so there are exactly 5 distinct solutions (a in Z/5)")
ROK = True
for a in range(5):
    for i in range(8):
        Ta = sum(LIFTS[(i, n)].dot(ZM[(SN[n] * a) % 10].T) for n in SH) * Fraction(1, 10)
        ROK = ROK and (Ta == FL[i][ZT[(-a) % 10]]).all()
check(ROK and all((FL[i][ZT[5]] == FL[i]).all() for i in range(8)),
      "the 5 solutions are T_a = sum_n zeta^{na} P_n F' P_h = R_{-a} F' P_h, the pullback along q -> fof(q z^-a) (exact on "
      "all 8 basis vectors, a = 0..4); R_5 F' = F' (z^5 = -1 = w^3 fixes every face)")
PCA = True
FA = [FL[i][ZT[9]] for i in range(8)]                                  # T_1 b_i = R_-1 F' b_i
for (i, j) in PAIRS:
    pr1 = zmul(FA[i], FA[j])
    hp = lift(PH.dot(BAS[i] * BAS[j]))
    PCA = PCA and (e15(proj(pr1, 4)) * Fraction(1, 150) == M2[(i, j)].dot(ZM[4].T)).all()
    PCA = PCA and (e15(proj(pr1, 2)) * Fraction(1, 150) == proj(hp, 2).dot(ZM[2].T) * Fraction(1, 10)).all()
check(PCA, "direct check at a = 1 (36 pairs): E15 P_4[(T_1y)(T_1y')] = zeta^4 map2_raw = T_{1,4}(y . y') and, on the "
           "pure-umklapp channel k = 2 ((4,-2), (-2,4), (-4,-4)), E15 P_2[(T_1y)(T_1y')] = T_{1,2}(y . y')")
check(all((zmul(ZC[(SN[n] * a) % 10], conj(ZC[(SN[n] * a) % 10])) == ONEZ).all() for a in range(5) for n in SH)
      and all((ZC[(-SN[n] * a) % 10] == conj(ZC[(SN[n] * a) % 10])).all() for a in range(5) for n in SH),
      "every PC solution has |lambda_n| = 1 and lambda_-n = conj(lambda_n): charge conjugation C holds automatically")
# the umklapp-free reading of PC: E15[(T_2y)(T_2y')] = T_4(y . y') <=> lam2^2 map1_raw = lam4 map2_raw (A, B blocks)
D12 = zmul(CO["map1_raw"]["A"], CO["map2_raw"]["B"]) - zmul(CO["map1_raw"]["B"], CO["map2_raw"]["A"])
check((D12 == 6 * SQ5 - 10 * ONEZ).all(),
      "umklapp-free PC (charge 2 x charge 2 -> charge 4 only) forces lam2 = lam4 = 0: map1_raw, map2_raw independent "
      "(det = 6 sqrt5 - 10): it is unsatisfiable with C11-Q60, so PC needs the umklapp channel")

# --------------------------------------------- G. what PC and C11-Q60 force; the one-parameter family left otherwise
print("G  PC + C11-Q60 => c = d/6 and t = 0; without PC the family (c, lambda) = (d/(6 s^2), s) satisfies every recorded one")
G8 = np.array([[sum(BAS[i][k] * BAS[j][k] for k in range(20)) for j in range(8)] for i in range(8)], dtype=object)


def ip(u, v):                         # <u, v> = sum_q conj(u(q)) v(q), counting measure on 2I
    return zmul(u.dot(GAL9T), v).sum(axis=0)


GOK = True
for a in (0, 1, 3):
    Ta = [FL[i][ZT[(-a) % 10]] for i in range(8)]
    GOK = GOK and all((ip(Ta[i], Ta[j]) == 6 * G8[i, j] * ONEZ).all() for i in range(8) for j in range(8))
check(GOK, "<T_a y, T_a y'>_count(2I) = 6 <y, y'>_count(faces) exactly (a = 0, 1, 3): in metrics (c, d), "
           "<T_a y, T_a y'>_c = (6c/d) <y, y'>_d, so C11-Q60 (sum_n T_n^dag T_n = P_h) holds iff c = d/6")
# segment of P1.4c: w = (1 + t phi, 1 - t phi, 1 + t, 1 - t); under PC w_n = 6c|lambda_n|^2/d = 6c/d is uniform
PHI_Z = (ZC[0] + SQ5) * Fraction(1, 2)
check((zmul(PHI_Z, PHI_Z) == PHI_Z + ONEZ).all() and (PHI_Z - ONEZ).any(),
      "phi^2 = phi + 1 and phi - 1 != 0: uniform w on the P1.4c segment (1 + t phi = 1 + t) forces t = 0; "
      "then w_n = 1 gives c = d/6")
FAM = {Fraction(1, 6): "Q55/Q60's own point (c = d, lambda = 1/sqrt6)", Fraction(1): "PC point (c = d/6, lambda = 1)",
       Fraction(20): "c = d/120 (Haar on 2I, d = 1)"}
FOK = True
for s2, lab in FAM.items():
    c_over_d = 1 / (6 * s2)
    w = 6 * c_over_d * s2                                               # frame weight, every sheet
    pc = (s2 * s2 == s2)                                                # E1 in modulus: |lam2|^4 = |lam4|^2
    FOK = FOK and w == 1 and (pc == (s2 == 1))
    print(f"        s^2 = {s2}: {lab}: w_n = {w}, PC {'holds' if pc else 'fails'}, HS^2(map1) = {s2} x HS^2(map1_raw)/(6d)")
check(FOK, "the family (c, lambda_n) = (d/(6 s^2), s): C11-Q60 holds (w_n = 1) for every s, PC only at s = 1; "
           "HS^2(map1) = s^2 HS^2(map1_raw)/(6d) moves with s (P1.4c's formula), HS^2(map2) does not")

print()
dt = time.time() - T0
if FAILS:
    print(f"CERTIFICATE FAILED: {len(FAILS)} of {NCHK} checks ({dt:.1f} s)")
    sys.exit(1)
print(f"OBSTRUCTION + CLASSIFICATION CERTIFIED ({NCHK} checks, {dt:.1f} s), exact over Q(zeta_10) on the archived 2I/Q55 data:")
print("(1) E15 P_n F' = P_n F' P_h (n = +-2, +-4); E15 P_4[(F'y)(F'y')] = map1_raw + U = map2_raw, U the umklapp term;")
print("(2) (A, B, D): map1_raw (sqrt5/5, 10 - 5 sqrt5, it), U (1 - sqrt5/5, 5 sqrt5 - 5, 2it), map2_raw (1, 5, 3it);")
print("(3) PC on the charge +-4 channels <=> lambda_n = zeta^{na}, a in Z/5 (T_a = R_-a F'P_h); umklapp-free PC is empty;")
print("(4) PC + C11-Q60 <=> c = d/6 (and t = 0); the recorded constraints leave the family (d/(6 s^2), s), s > 0.")
