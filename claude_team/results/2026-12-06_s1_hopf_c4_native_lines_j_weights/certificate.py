#!/usr/bin/env python3
"""s1 · P1.4b · LEMMA certificate: J-weight placement of the two native C_{+4} lines (section product, face product).

Setting (P1.4a, check s1.hopf_eigen15_a5_type).  H8 = 4_3 + 4_5 on the 20 Hopf faces, V_4^15 = the A5 irrep 4,
Hom_A5(Sym^2 H8, V_4^15) = Sym^2 M* (dim 3), J = X/sqrt15 with X the rational antisymmetric A5-commutant, X^2 = -15 P_h.
The two native quadratic maps of the explorer's proposal (2026-12-06_hopf_section_product), rebuilt here independently:
    map1(y, y') = E15[ (P_2 F'y) . (P_2 F'y') ]      (lift to the charge-2 Hopf sheet, then the section product on 2I)
    map2(y, y') = P_4 F' P_h (y (.) y')              (face pointwise product, project to H8, then lift to the 4-sheet)
Every C in the 3-dim space is kappa (x) q with q a complex quadratic form on M.  With kappa := map2 on 4_3 x 4_3 and
a, a' in 4_3, three scalars in Q(zeta_10) fix C:
    C(a, a') = A kappa(a, a'),   C(Xa, Xa') = B kappa(a, a'),   C(a, Xa') = D kappa(a, a').
In the J-adapted basis (e_3, e_5 = J e_3) of M:  q33 = A, q55 = B/15, q35 = D/sqrt15, and with s = i sqrt15 (s^2 = -15)
    weight 0:   c0 = A + B/15          (coefficient of C o (pi10 (x) pi01 + pi01 (x) pi10) on 4_3 x 4_3 is c0/2)
    weight +-4: c+- = (A - B/15) -+ (2 s/15) D   (coefficient of C o (pi10 (x) pi10), pi10 = (1 - sX/15)/2, is c+/4)
Parts
  A  anchor: archived hopf_charged_carrier.py -> exact 2I, fibre, faces, P3, P5; X from the face orbitals, X^2 = -15 P_h.
  B  Q(zeta_10) arithmetic (4-vectors on 1, z, z^2, z^3), the sheet operators P_n, the 600-cell L = 12 - A_right,
     E15 on V_4 = (L-12)(L^2-20L+80)/15; every vector used is checked to lie in V_4 and in the L = 15 eigenspace.
  C  both maps on 4_3 x 4_3, X4_3 x X4_3, 4_3 x X4_3: each block is a Q(zeta)-multiple of kappa (all pairs, all 120
     points): the coordinates (A, B, D) of map1 and map2.  Re-derivation of the explorer's T5 ratios.
  D  J-placement: C(X.,X.) = +15 C (pure weight 0)?  = -15 C (no weight 0)?  c0, c+ c-, |c+|^2 - |c-|^2; the J-pure
     projections, checked directly by evaluating C(pi10 a, pi10 a') over Q(zeta_10)(s); reality (A, B real, D imaginary);
     |c+| > |c-| > 0 by arb balls (orientation J = +X/sqrt15).
  E  the section product's leak 15(1 - E15) mu(T_2 y, T_2 y'): L = 12, its kappa5-frame coordinates and J-weights (all
     non-zero), and the direct evaluation of the J-holomorphic leak.
  F  closed forms with t = tan(pi/5) = sqrt(5 - 2 sqrt5), as exact identities in Q(sqrt5) inside Q(zeta_10).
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


# ------------------------------------------------------------------------- C. the two maps and their coordinates
print("C  map1 (section product) and map2 (face product) on the blocks of H8 (exact over Q(zeta_10))")
cols, basis3 = [], []
for f in range(20):
    v = N3[:, f]
    trial = basis3 + [v]
    M = np.array([[Fraction(int(x)) for x in col] for col in trial], dtype=object)
    # rank by fraction elimination
    R = [list(r) for r in M]
    rank, rc = 0, 0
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
        basis3.append(v)
    if len(basis3) == 4:
        break
a3 = [np.array([Fraction(int(x)) for x in v], dtype=object) for v in basis3]
check(len(a3) == 4 and all((P3.dot(v) == v).all() for v in a3), "4 independent integer vectors a_1..a_4 spanning 4_3")
xa = [X.dot(v) for v in a3]
check(all((P5.dot(v) == v).all() for v in xa), "X a_i lie in 4_5")
LIFT2 = {}
for key, v in [(("a", i), a3[i]) for i in range(4)] + [(("x", i), xa[i]) for i in range(4)]:
    LIFT2[key] = proj(lift(v), 2)
check(all(in_sheet(LIFT2[k], 2) and is_l15(LIFT2[k]) for k in LIFT2),
      "the 8 lifts 10 P_2 F'y (y = a_i, X a_i) lie in V_2 and in the L = 15 eigenspace (Q55 Thm 2, exact)")


def map1(k1, k2):
    prod = zmul(LIFT2[k1], LIFT2[k2])
    out = e15(prod)
    EVAL_OK.append(bool(in_sheet(prod, 4) and in_sheet(out, 4) and is_l15(out) and (e15(out) == 15 * out).all()))
    return out


def map2(v1, v2):
    m = PH.dot(v1 * v2)
    out = proj(lift(m), 4)
    EVAL_OK.append(bool((PH.dot(m) == m).all() and in_sheet(out, 4) and is_l15(out)))
    return out


PAIRS = [(i, j) for i in range(4) for j in range(4)]
BLK = {}
for name, fn in (("map1", lambda p, q: map1(p, q)),
                 ("map2", lambda p, q: map2(a3[p[1]] if p[0] == "a" else xa[p[1]], a3[q[1]] if q[0] == "a" else xa[q[1]]))):
    BLK[name] = {"A": {(i, j): fn(("a", i), ("a", j)) for i, j in PAIRS},
                 "B": {(i, j): fn(("x", i), ("x", j)) for i, j in PAIRS},
                 "D": {(i, j): fn(("a", i), ("x", j)) for i, j in PAIRS}}
check(len(EVAL_OK) == 96 and all(EVAL_OK), f"all {len(EVAL_OK)} evaluations: every product (T_2 y)(T_2 y') lies in V_4, "
      "every E15 output and map2 output lies in V_4 and in L = 15, and 15 E15 is 15 x idempotent on them")
KAP = BLK["map2"]["A"]
check(all((KAP[(i, j)] == KAP[(j, i)]).all() for i, j in PAIRS) and any(KAP[p].any() for p in PAIRS),
      "kappa := map2 on 4_3 x 4_3 is symmetric and non-zero")
ref = next((p, q) for p in PAIRS for q in range(N) if KAP[p][q].any())


def ratio(blk):
    p, q = ref
    r = zmul(blk[p][q], zinv(KAP[p][q]))
    ok = all((zmul(np.broadcast_to(r, KAP[pp].shape), KAP[pp]) == blk[pp]).all() for pp in PAIRS)
    return r, ok


COORD = {}
for name in ("map1", "map2"):
    COORD[name] = {}
    for key in ("A", "B", "D"):
        r, ok = ratio(BLK[name][key])
        COORD[name][key] = r
        check(ok, f"{name}: block {key} is exactly {key} kappa on all 16 pairs x 120 points (Schur: Hom(4 (x) 4, 4) = 1)")


def show(v):
    terms = [f"{v[k]}" + ("" if k == 0 else f" z^{k}") for k in range(4) if v[k] != 0]
    return " + ".join(terms) if terms else "0"


for name in ("map1", "map2"):
    for key in ("A", "B", "D"):
        print(f"        {name}: {key} = {show(COORD[name][key])}  (~ {to_c(COORD[name][key]):.6f})")
A1, B1, D1 = (COORD["map1"][k] for k in "ABD")
A2, B2, D2 = (COORD["map2"][k] for k in "ABD")
check((A2 == ZC[0]).all(), "map2: A = 1 (normalisation of kappa)")
# the explorer's T5: map1 = (1/sqrt5, 2 - sqrt5, 1/3) x sigma in map2's own block basis (M33, M55, M35)
sig = zmul(A1, SQ5)                                                    # sigma = sqrt5 A1/A2
T5_55 = zmul(zmul(B1, zinv(B2)), zinv(2 * ZC[0] - SQ5))               # (B1/B2)/(2 - sqrt5)
T5_35 = 3 * zmul(D1, zinv(D2))                                         # 3 D1/D2
check((sig == T5_55).all() and (sig == T5_35).all(),
      "explorer's T5 re-derived: (A1/A2, B1/B2, D1/D2) = sigma (1/sqrt5, 2 - sqrt5, 1/3), one common sigma = "
      + show(sig))

# ------------------------------------------------------------------------------------------- D. J-placement
print("D  J-weight placement (J = X/sqrt15; s = i sqrt15, s^2 = -15)")
J = {}
for name in ("map1", "map2"):
    A_, B_, D_ = (COORD[name][k] for k in "ABD")
    c0 = A_ + B_ * F15
    xx = A_ - B_ * F15
    v = -2 * D_ * F15                                                   # c+ = xx + v s, c- = xx - v s
    cpcm = zmul(xx, xx) + 15 * zmul(v, v)                              # c+ c- = xx^2 - v^2 s^2
    J[name] = dict(c0=c0, x=xx, v=v, cpcm=cpcm)
    plus15 = (B_ == 15 * A_).all() and not D_.any()
    minus15 = (B_ == -15 * A_).all()
    check(not plus15, f"{name}: C(X.,X.) != +15 C, so {name} is NOT pure weight 0")
    check(not minus15, f"{name}: C(X.,X.) != -15 C, so {name} HAS a weight-0 part: c0 = {show(c0)} != 0")
    check(cpcm.any(), f"{name}: c+ c- = (A - B/15)^2 + (4/15) D^2 = {show(cpcm)} != 0, so both weight +4 and weight -4 "
                      "parts are non-zero (they are Galois conjugates over Q(zeta_10) under s -> -s)")
# direct check of the weight +4 projection over Q(zeta_10)(s): C(pi10 a, pi10 a') with pi10 = (1 - s X/15)/2.
# Elements u + v s are pairs (u, v); s^2 = -15.  C(pi10 a, pi10 a') = (1/4)[C(a,a') - (s/15)(C(Xa,a') + C(a,Xa'))
#   + (s^2/225) C(Xa, Xa')]; the s-part uses C(Xa, a') = C(a', Xa) (symmetry of both maps, checked here).
for name in ("map1", "map2"):
    Bk = BLK[name]
    symD = all((Bk["D"][(i, j)] == Bk["D"][(j, i)]).all() for i, j in PAIRS)
    ok = symD
    for i, j in PAIRS:
        u = (Bk["A"][(i, j)] - Bk["B"][(i, j)] * F15) * Fraction(1, 4)       # rational part
        vv = -(Bk["D"][(j, i)] + Bk["D"][(i, j)]) * Fraction(1, 60)          # s part
        cp = J[name]["x"] * Fraction(1, 4), J[name]["v"] * Fraction(1, 4)
        ok &= (u == zmul(np.broadcast_to(cp[0], KAP[(i, j)].shape), KAP[(i, j)])).all()
        ok &= (vv == zmul(np.broadcast_to(cp[1], KAP[(i, j)].shape), KAP[(i, j)])).all()
        ok &= ((u.any() or vv.any()) or not KAP[(i, j)].any())
    check(ok, f"{name}: C(pi10 a_i, pi10 a_j) = (c+/4) kappa(a_i, a_j) for all 16 pairs over Q(zeta_10)(s) "
              "(direct evaluation of the J-holomorphic projection; non-zero)")
# moduli |c+|^2 - |c-|^2 = 2 (v xbar - x vbar) s  (real); zero iff v xbar is real
for name in ("map1", "map2"):
    xx, v = J[name]["x"], J[name]["v"]
    im2 = zmul(v, conj(xx)) - zmul(xx, conj(v))                       # = 2 i Im(v xbar)
    J[name]["im2"] = im2
    cp = to_c(xx) + to_c(v) * 1j * 15 ** 0.5
    cm = to_c(xx) - to_c(v) * 1j * 15 ** 0.5
    c0 = to_c(J[name]["c0"])
    J[name]["num"] = (cp, to_c(J[name]["c0"]), cm)
    print(f"        {name}: c+ ~ {cp:.6f}, c0 ~ {c0:.6f}, c- ~ {cm:.6f};  |c+| : |c0| : |c-| ~ "
          f"{abs(cp):.6f} : {abs(c0):.6f} : {abs(cm):.6f}")
    check((not im2.any()) == (abs(abs(cp) - abs(cm)) < 1e-9),
          f"{name}: exact test of |c+| = |c-| (v xbar real: {not im2.any()}) agrees with the float evaluation")
    J[name]["eq"] = not im2.any()
# relative position of the two lines in J-coordinates: are the J-holomorphic projections in the same ratio as the
# weight-0 parts?  (map1 = lambda map2 on the +4 line and on the 0 line iff they are proportional)
ratio0 = zmul(J["map1"]["c0"], zinv(J["map2"]["c0"]))
# c+(map1)/c+(map2) = (x1 + v1 s)/(x2 + v2 s) = (x1 + v1 s)(x2 - v2 s)/(x2^2 + 15 v2^2)
den = zmul(J["map2"]["x"], J["map2"]["x"]) + 15 * zmul(J["map2"]["v"], J["map2"]["v"])
num_u = zmul(J["map1"]["x"], J["map2"]["x"]) + 15 * zmul(J["map1"]["v"], J["map2"]["v"])
num_v = zmul(J["map1"]["v"], J["map2"]["x"]) - zmul(J["map1"]["x"], J["map2"]["v"])
rp_u, rp_v = zmul(num_u, zinv(den)), zmul(num_v, zinv(den))
check(rp_v.any(), "c+(map1)/c+(map2) is NOT in Q(zeta_10): its s-part is non-zero (exact)")
check(not ((rp_u == ratio0).all() and not rp_v.any()),
      "map1 and map2 are different lines (c+ ratio != c0 ratio), as the explorer found")
print(f"        c0(map1)/c0(map2) = {show(ratio0)} (~ {to_c(ratio0):.6f});  c+(map1)/c+(map2) = "
      f"[{show(rp_u)}] + [{show(rp_v)}] s (~ {to_c(rp_u) + to_c(rp_v) * 1j * 15 ** 0.5:.6f})")

# reality in the J-weight frame: A, B real and D imaginary  =>  c+, c0, c- all real (relative to kappa)
for name in ("map1", "map2"):
    A_, B_, D_ = (COORD[name][k] for k in "ABD")
    check((conj(A_) == A_).all() and (conj(B_) == B_).all() and (conj(D_) == -D_).all(),
          f"{name}: A, B real and D purely imaginary (exact): c+, c0, c- are all REAL multiples of the kappa-frame")
# rigorous sign of |c+| - |c-| (arb balls; the sign depends on the orientation J = +X/sqrt15)
import flint                                                        # noqa: E402  (python-flint, as in P1.4a)
ZA = flint.acb(flint.arb(1) / 5).exp_pi_i()                         # zeta = e^{i pi/5}
SA = flint.acb(0, flint.arb(15).sqrt())


def to_acb(v):
    return sum((flint.acb(flint.arb(flint.fmpq(Fraction(v[k]).numerator, Fraction(v[k]).denominator))) * ZA ** k
                for k in range(4)), flint.acb(0))


for name in ("map1", "map2"):
    cpA = to_acb(J[name]["x"]) + to_acb(J[name]["v"]) * SA
    cmA = to_acb(J[name]["x"]) - to_acb(J[name]["v"]) * SA
    c0A = to_acb(J[name]["c0"])
    gap = abs(cpA) - abs(cmA)
    check(gap > 0 and abs(c0A) > 0, f"{name}: |c+| > |c-| > 0 rigorously (arb): |c+|/|c-| in "
                                     f"{(abs(cpA) / abs(cmA)).str(5, radius=False)}, |c0|/|c+| in "
                                     f"{(abs(c0A) / abs(cpA)).str(5, radius=False)}")

# ------------------------------------------- E. the section product's L != 15 part (explorer T4) under the J-reading
print("E  the leak (1 - E15) mu(T_2 y, T_2 y') of the section product and its J-weights (exact)")
LEAK = {k: {} for k in "ABD"}
for i, j in PAIRS:
    for key, (k1, k2) in (("A", (("a", i), ("a", j))), ("B", (("x", i), ("x", j))), ("D", (("a", i), ("x", j)))):
        prod = zmul(LIFT2[k1], LIFT2[k2])
        LEAK[key][(i, j)] = 15 * prod - e15(prod)                     # 15 (1 - E15) prod
check(all((Lop(LEAK[k][p]) == 12 * LEAK[k][p]).all() and in_sheet(LEAK[k][p], 4) for k in LEAK for p in PAIRS),
      "the non-15 part of every product (T_2 y)(T_2 y') lies in V_4 at L = 12 (the 5 of V_4 = 3' + 4 + 5; explorer T4)")
K5 = LEAK["A"]
ref5 = next(((p, q) for p in PAIRS for q in range(N) if K5[p][q].any()), None)
check(ref5 is not None and all((K5[(i, j)] == K5[(j, i)]).all() for i, j in PAIRS),
      "the leak on 4_3 x 4_3 is non-zero and symmetric: kappa5 := 15(1 - E15) mu(T_2 ., T_2 .) on 4_3 x 4_3")
C5 = {}
for key in "ABD":
    p, q = ref5
    r = zmul(LEAK[key][p][q], zinv(K5[p][q]))
    C5[key] = r
    check(all((zmul(np.broadcast_to(r, K5[pp].shape), K5[pp]) == LEAK[key][pp]).all() for pp in PAIRS),
          f"leak block {key} = {show(r)} x kappa5 on all 16 pairs x 120 points (Hom(4 (x) 4, 5) = 1)")
c0_5 = C5["A"] + C5["B"] * F15
x5 = C5["A"] - C5["B"] * F15
v5 = -2 * C5["D"] * F15
cpcm5 = zmul(x5, x5) + 15 * zmul(v5, v5)
check(c0_5.any(), f"the leak has a weight-0 part: c0 = {show(c0_5)} != 0")
check(cpcm5.any(), f"the leak has non-zero weight +4 AND weight -4 parts: c+ c- = {show(cpcm5)} != 0 (Galois "
                   "conjugates over Q(zeta_10)); so the J-holomorphic section product mu(T_2 pi10 y, T_2 pi10 y) still "
                   "leaves the 15 sector")
okdir = True
for i, j in PAIRS:
    u = (LEAK["A"][(i, j)] - LEAK["B"][(i, j)] * F15) * Fraction(1, 4)
    vv = -(LEAK["D"][(j, i)] + LEAK["D"][(i, j)]) * Fraction(1, 60)
    okdir &= (u == zmul(np.broadcast_to(x5 * Fraction(1, 4), K5[(i, j)].shape), K5[(i, j)])).all()
    okdir &= (vv == zmul(np.broadcast_to(v5 * Fraction(1, 4), K5[(i, j)].shape), K5[(i, j)])).all()
check(okdir, "direct evaluation: 15(1 - E15) mu(T_2 pi10 a_i, T_2 pi10 a_j) = (c+/4) kappa5(a_i, a_j) over Q(zeta_10)(s), "
             "all 16 pairs, non-zero")
cp5 = to_acb(x5) + to_acb(v5) * SA
cm5 = to_acb(x5) - to_acb(v5) * SA
print(f"        leak: A = {show(C5['A'])}, B = {show(C5['B'])}, D = {show(C5['D'])};  |c+| : |c0| : |c-| ~ "
      f"{abs(cp5).str(6, radius=False)} : {abs(to_acb(c0_5)).str(6, radius=False)} : {abs(cm5).str(6, radius=False)}")

# closed forms, t := tan(pi/5) = sqrt(5 - 2 sqrt5): D = i d with d > 0 and d^2 checked exactly in Q(sqrt5)
print("F  closed forms (t = tan(pi/5) = sqrt(5 - 2 sqrt5); exact identities in Q(zeta_10), signs by arb)")
ONEZ = ZC[0]
T2 = 5 * ONEZ - 2 * SQ5                                                 # t^2
check((A2 == ONEZ).all() and (B2 == 5 * ONEZ).all() and (zmul(D2, D2) == -9 * T2).all()
      and to_acb(D2).imag > 0, "map2: (A, B, D) = (1, 5, 3 i t)")
check((A1 == 30 * SQ5).all() and (B1 == 750 * (2 * ONEZ - SQ5)).all() and (D1 == 50 * D2).all(),
      "map1: (A, B, D) = (30 sqrt5, 750 (2 - sqrt5), 150 i t)")
check((J["map2"]["c0"] == Fraction(4, 3) * ONEZ).all() and (J["map1"]["c0"] == 100 * ONEZ - 20 * SQ5).all(),
      "c0(map2) = 4/3, c0(map1) = 100 - 20 sqrt5")
check((J["map2"]["x"] == Fraction(2, 3) * ONEZ).all() and (J["map1"]["x"] == 80 * SQ5 - 100 * ONEZ).all(),
      "c+-(map2) = 2/3 +- (2 sqrt15/5) t,  c+-(map1) = 80 sqrt5 - 100 +- 20 sqrt15 t  (c+- = x +- 2d/sqrt15)")
check((C5["A"] == ONEZ).all() and (C5["B"] == 10 * SQ5 - 25 * ONEZ).all() and (zmul(C5["D"], C5["D"]) == -5 * T2).all()
      and to_acb(C5["D"]).imag > 0 and (c0_5 == Fraction(2, 3) * (SQ5 - ONEZ)).all()
      and (x5 == Fraction(1, 3) * (8 * ONEZ - 2 * SQ5)).all(),
      "leak (kappa5 frame): (A, B, D) = (1, 10 sqrt5 - 25, i sqrt5 t); c0 = 2(sqrt5 - 1)/3, c+- = (8 - 2 sqrt5)/3 +- 2t/sqrt3")

print()
dt = time.time() - T0
if FAILS:
    print(f"CERTIFICATE FAILED: {len(FAILS)} of {NCHK} checks ({dt:.1f} s)")
    sys.exit(1)
print(f"LEMMA CERTIFIED ({NCHK} checks, {dt:.1f} s): on the archived 2I/Q55 data, the section product (map1) and the face")
print("product (map2) both have non-zero weight +4, 0 and -4 parts under J = X/sqrt15, with real J-coordinates and")
print("|c+| > |c-|; their J-holomorphic projections are non-zero, so the J-reading of C3' sends both native lines to the")
print("same C_{+4} line. The section product's L = 12 (type-5) leak also has all three J-weights: the J-reading does not")
print("remove it.")
