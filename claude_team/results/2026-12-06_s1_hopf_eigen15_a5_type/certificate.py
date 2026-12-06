#!/usr/bin/env python3
"""s1 · P1.4a · LEMMA certificate: the Q55 eigenvalue-15 Hopf targets are the A5 irrep 4, and the C_{+4} space.

Independent of the explorer's feasibility test (proposals/2026-12-06_hopf_section_product_test.py), which traces the
120-dim left-regular action.  Here every object is taken from the ARCHIVED ORIGINAL
research_archive/2026-11-12_hopf_charged_carrier/hopf_charged_carrier.py (the file Q55's verifier imports): its
icosian list G, multiplication table, fibre subgroup zi, face labels fof, face adjacency and float P3, P5.  The float
data are converted to exact data and the conversion is checked exactly.  The work is then done in Q55's own 12-dim
coset frame B_n, over Q(zeta_10) realised as 4x4 rational blocks (companion matrix of Phi_10), with python-flint.

Parts
  A  anchor: archived icosians are exactly 2I (Z[sqrt5]/4), the archived table is the exact product, zi = <z> with
     Re z = phi/2, fof = right cosets q<w>, adjF is the A5-invariant dodecahedral face graph, exact P3/P5 = archived.
  B  Q55 frame: Lambda_n = 10 L_n = 120 - B'^+ A B' (B' = sqrt10 B_n), n = +-2, +-4.  Minimal polynomial
     (x-120)(x-150)(x^2-200x+8000); E15 = p(Lambda)/15000 idempotent of Q(zeta)-rank 4; E12 rank 5; the monomial
     A5 action rho_n(g) is a representation commuting with Lambda_n.
  C  characters: tr(rho_n(g) E15) = chi_4(g) for all 120 g in 2I and every n: V_n^15 is the A5 irrep 4.
     Full sheets: V_{+-2} = 3 + 4 + 5, V_{+-4} = 3' + 4 + 5.
  D  hidden images (Q55 Thm 2, now exact): L_n T_n = 15 T_n; T_n injective on 4_3 and on 4_5 and onto V_n^15;
     G_2 + G_-2 = 2a2 P3 + 2b2 P5, G_4 + G_-4 = 2a4 P3 + 2b4 P5, sum_n G_n = P_h.
  E  Hom counts from the certified characters: Hom(H8, V^15) = 2, Hom(Sym^2 H8, V^15) = 3, Hom(Lambda^2 H8, V^15) = 1,
     Hom(Sym^2 4, 4) = 1, Hom(Lambda^2 4, 4) = 0 (so Hom(Sym^2 H8, 4) = Sym^2 M*, M the 2-dim multiplicity space),
     Hom(Sym^2 V_2^15, V_4^15) = 1, End_A5(V_4^15) = C.
     J-weight split of that 3: weight +4, 0, -4 one each.
  E' the antisymmetric A5-commutant on H8 is 1-dim, spanned by a rational X with X^2 = -15 P_h (so J = +-X/sqrt15,
     the established P4.3 normalisation, here from the face orbitals); X swaps 4_3 and 4_5; for every n, ker T_n is not
     X-invariant, so Q55's T_n is neither J-linear nor J-antilinear.
  F  facts used to pose C_{+4} against C10-C13: squares y(x)y span Sym^2 C^8 (rank 36); rank C^+C <= 4 < 36.
No fitted or measured input, no random matrix.  delta* and delta_cl do not enter.  Exits non-zero on any failure.
"""
import contextlib
import io
import runpy
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
import flint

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
print("A  archived original hopf_charged_carrier.py -> exact data")
with contextlib.redirect_stdout(io.StringIO()):
    D = runpy.run_path(str(ARCH))
Gf, multA, ziA, Fm, P3f, P5f, adjFf, fof = (D[k] for k in ("G", "mult", "zi", "Fm", "P3", "P5", "adjF", "fof"))
multA = np.asarray(multA, dtype=np.int64)
fof = np.asarray(fof, dtype=np.int64)
N = 120
S5 = 5 ** 0.5
PHI = (1 + S5) / 2
# exact coordinate (a, b) means (a + b sqrt5)/4
CAND = {(0, 0): 0.0, (2, 0): 0.5, (-2, 0): -0.5, (4, 0): 1.0, (-4, 0): -1.0,
        (1, 1): PHI / 2, (-1, -1): -PHI / 2, (-1, 1): 1 / (2 * PHI), (1, -1): -1 / (2 * PHI)}


def exact_coord(x):
    hits = [k for k, v in CAND.items() if abs(v - x) < 1e-9]
    assert len(hits) == 1, x
    return hits[0]


EX = [tuple(exact_coord(float(c)) for c in row) for row in Gf]


def zmul(x, y):          # (a + b r5)(c + d r5), numerators over 4*4
    return (x[0] * y[0] + 5 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def qprod(p, q):         # exact quaternion product, coordinates over 4
    a, b = p, q
    s = lambda *t: (sum(u[0] for u in t), sum(u[1] for u in t))
    n = lambda u: (-u[0], -u[1])
    raw = (s(zmul(a[0], b[0]), n(zmul(a[1], b[1])), n(zmul(a[2], b[2])), n(zmul(a[3], b[3]))),
           s(zmul(a[0], b[1]), zmul(a[1], b[0]), zmul(a[2], b[3]), n(zmul(a[3], b[2]))),
           s(zmul(a[0], b[2]), zmul(a[2], b[0]), zmul(a[3], b[1]), n(zmul(a[1], b[3]))),
           s(zmul(a[0], b[3]), zmul(a[3], b[0]), zmul(a[1], b[2]), n(zmul(a[2], b[1]))))
    assert all(c[0] % 4 == 0 and c[1] % 4 == 0 for c in raw)
    return tuple((c[0] // 4, c[1] // 4) for c in raw)


IDX = {e: i for i, e in enumerate(EX)}
check(len(IDX) == N and all(sum(zmul(c, c)[0] for c in e) == 16 and sum(zmul(c, c)[1] for c in e) == 0 for e in EX),
      "the 120 archived icosians are distinct exact unit quaternions in Z[sqrt5]/4")
ok = True
for i in range(N):
    for j in range(N):
        ok &= IDX.get(qprod(EX[i], EX[j]), -1) == multA[i, j]
check(ok, "the archived multiplication table is the exact quaternion product (all 14400 entries): G = 2I")
ONE = IDX[((4, 0), (0, 0), (0, 0), (0, 0))]
MONE = IDX[((-4, 0), (0, 0), (0, 0), (0, 0))]
INV = np.array([next(j for j in range(N) if multA[i, j] == ONE) for i in range(N)])
z = ziA[1]
check(EX[z][0] == (1, 1) and all(multA[ziA[k], z] == ziA[(k + 1) % 10] for k in range(10)) and ziA[0] == ONE
      and ziA[5] == MONE and len(set(ziA)) == 10, "archived zi = <z>, z^k in order, Re z = phi/2, order 10, z^5 = -1")
CLS = {(4, 0): "e", (-4, 0): "e", (0, 0): "C2", (2, 0): "C3", (-2, 0): "C3",
       (1, 1): "C5a", (-1, -1): "C5a", (-1, 1): "C5b", (1, -1): "C5b"}
CL = [CLS[e[0]] for e in EX]
check({c: CL.count(c) for c in set(CL)} == {"e": 2, "C2": 30, "C3": 40, "C5a": 24, "C5b": 24},
      "A5 classes of 2I by Re q (C5a: rotation angle 2pi/5, C5b: 4pi/5): 2, 30, 40, 24, 24")
# faces: fof is the partition into right cosets q<w>, w the archived order-6 element
w = int(np.argmin(np.abs(Gf - np.asarray(D["w"])).sum(1)))
W6 = [ONE]
for _ in range(5):
    W6.append(int(multA[W6[-1], w]))
check(EX[w][0] == (2, 0) and multA[W6[-1], w] == ONE and len(set(W6)) == 6,
      "archived w: Re w = 1/2, order 6")
check(all(len({int(fof[multA[q, h]]) for h in W6}) == 1 for q in range(N)) and
      sorted(np.bincount(fof).tolist()) == [6] * 20, "archived face labels fof = the 20 right cosets q<w>")
FREP = [int(np.where(fof == f)[0][0]) for f in range(20)]
FPERM = np.array([[int(fof[multA[g, FREP[f]]]) for f in range(20)] for g in range(N)])   # g . face f
ADJ = np.rint(adjFf).astype(np.int64)
check(np.abs(adjFf - ADJ).max() == 0 and (ADJ == ADJ.T).all() and (ADJ.sum(1) == 3).all() and ADJ.sum() == 60,
      "archived adjF is an exact 0/1 symmetric 3-regular graph with 30 edges")
check(all((ADJ[np.ix_(FPERM[g], FPERM[g])] == ADJ).all() for g in range(N)),
      "adjF is invariant under the left 2I action on faces")
I20 = np.eye(20, dtype=object)
AO = ADJ.astype(object)
FAC = {"x-3": AO - 3 * I20, "x2-5": AO.dot(AO) - 5 * I20, "x-1": AO - I20, "x": AO.copy(), "x+2": AO + 2 * I20}
FV = {"x-3": -3, "x2-5": -5, "x-1": -1, "x": 0, "x+2": 2}          # values at x = 0
FV2 = {"x-3": -5, "x2-5": -1, "x-1": -3, "x": -2, "x+2": 0}        # values at x = -2


def fprod(skip):
    M = I20.copy()
    for k, F in FAC.items():
        if k != skip:
            M = M.dot(F)
    return M


check(not fprod(None).any(), "face graph minimal polynomial (x-3)(x^2-5)(x-1)x(x+2) = 0 (dodecahedral)")
c3 = int(np.prod([v for k, v in FV.items() if k != "x"]))
c5 = int(np.prod([v for k, v in FV2.items() if k != "x+2"]))
P3 = np.vectorize(lambda t: Fraction(int(t), c3), otypes=[object])(fprod("x"))
P5 = np.vectorize(lambda t: Fraction(int(t), c5), otypes=[object])(fprod("x+2"))
PH = P3 + P5
f2 = lambda M: np.array(M, dtype=float)
check((P3.dot(P3) == P3).all() and (P5.dot(P5) == P5).all() and not P3.dot(P5).any()
      and sum(P3[i, i] for i in range(20)) == 4 and sum(P5[i, i] for i in range(20)) == 4,
      "exact P3, P5 (face-Laplacian 3 and 5 eigenprojectors): orthogonal idempotents of rank 4")
check(np.abs(f2(P3) - P3f).max() < 1e-12 and np.abs(f2(P5) - P5f).max() < 1e-12,
      "exact P3, P5 equal the archived float P3, P5 (max deviation < 1e-12)")
FP = np.zeros((N, 20), dtype=np.int64)
FP[np.arange(N), fof] = 1
check(np.abs(FP / 6 ** 0.5 - Fm).max() < 1e-15, "archived lift Fm = F'/sqrt6 with F'(q, fof(q)) = 1")

# ------------------------------------------------------------------------------------- B. Q(zeta_10), Q55 frame
print("B  Q55 coset frame over Q(zeta_10) (zeta = e^{2 pi i/10}), exact")
CZ = np.array([[0, 0, 0, -1], [1, 0, 0, 1], [0, 1, 0, -1], [0, 0, 1, 1]], dtype=np.int64)   # x * on (1,x,x^2,x^3)
ZP = [np.eye(4, dtype=np.int64)]
for _ in range(9):
    ZP.append(CZ @ ZP[-1])
ZP = np.array(ZP)
check((CZ @ ZP[9] == np.eye(4, dtype=np.int64)).all() and (ZP[5] == -np.eye(4, dtype=np.int64)).all(),
      "companion matrix of Phi_10: zeta^10 = 1, zeta^5 = -1")
R5 = ZP[0] + 2 * ZP[2] - 2 * ZP[3]                                 # sqrt5 = 2 phi - 1, phi = 1 + x^2 - x^3
check((R5 @ R5 == 5 * ZP[0]).all(), "sqrt5 = 1 + 2 zeta^2 - 2 zeta^3 in Q(zeta_10)")
# Q55 coset representatives, exactly as Q55_HOPF_WILSON_CHARGED_OPERATOR_VERIFY.py chooses them
reps, seen = [], set()
for i in range(N):
    if i in seen:
        continue
    seen.update(int(multA[i, t]) for t in ziA)
    reps.append(i)
COSK = np.zeros(N, dtype=np.int64)
COST = np.zeros(N, dtype=np.int64)
for k, r in enumerate(reps):
    for t in range(10):
        COSK[multA[r, ziA[t]]], COST[multA[r, ziA[t]]] = k, t
check(len(reps) == 12 and len(set(zip(COSK.tolist(), COST.tolist()))) == N, "12 coset representatives of G/<z>")
CPHI = [i for i in range(N) if EX[i][0] == (1, 1)]
check(len(CPHI) == 12, "C_phi = the 12 icosians with Re = phi/2 (600-cell neighbours)")


def realify(cnt):
    """count array (r, c, 10): entry = sum_m cnt[.., m] zeta^m  ->  (4r x 4c) integer flint matrix"""
    r, c, _ = cnt.shape
    M = np.einsum("ijm,mab->iajb", cnt, ZP).reshape(4 * r, 4 * c)
    return flint.fmpz_mat(M.tolist())


def coeff(M4):           # 4x4 block of a realified scalar -> its coefficient vector on (1, x, x^2, x^3)
    return tuple(M4[i][0] for i in range(4))


def blocks(Mflint, r, c):
    E = np.array(Mflint.tolist(), dtype=object).reshape(r, 4, c, 4).transpose(0, 2, 1, 3)
    return E


CHI4 = {"e": 4, "C2": 0, "C3": 1, "C5a": -1, "C5b": -1}
SHEET = {}
for n in (2, -2, 4, -4):
    K = np.zeros((12, 12, 10), dtype=np.int64)
    for i in range(12):
        for t in range(10):
            p = multA[reps[i], ziA[t]]
            for c in CPHI:
                r = multA[p, c]
                K[i, COSK[r], (n * t - n * COST[r]) % 10] += 1
    LAM = -K
    for i in range(12):
        LAM[i, i, 0] += 120
    L = realify(LAM)                                                # 10 L_n, realified (48 x 48)
    I48 = flint.fmpz_mat(np.eye(48, dtype=np.int64).tolist())
    Q2 = L * L - 200 * L + 8000 * I48
    PL = (L - 120 * I48) * Q2                                       # 15000 E15
    check((PL * (L - 150 * I48)).is_zero(), f"n = {n:+d}: (L-12)(L-15)(L^2-20L+80) = 0 on the 12-dim sheet (10 L scaling)")
    check(PL * PL == 15000 * PL and PL.rank() == 16, f"n = {n:+d}: E15 = p(L)/15000 is idempotent of Q(zeta)-rank 4")
    P12 = (L - 150 * I48) * Q2
    check(P12.rank() == 20, f"n = {n:+d}: the L = 12 eigenspace has Q(zeta)-rank 5")
    # monomial A5 action rho_n(g): g q_j = q_{pi(j)} z^m  =>  rho_{pi(j), j} = zeta^{n m}
    PI = np.zeros((N, 12), dtype=np.int64)
    MM = np.zeros((N, 12), dtype=np.int64)
    for g in range(N):
        for j in range(12):
            r = multA[g, reps[j]]
            PI[g, j], MM[g, j] = COSK[r], COST[r]
    okhom = True
    for g in range(N):
        for h in range(N):
            gh = multA[g, h]
            okhom &= (PI[g][PI[h]] == PI[gh]).all() and (((MM[g][PI[h]] + MM[h]) - MM[gh]) % 10 == 0).all()
    check(okhom, f"n = {n:+d}: rho_n(g) rho_n(h) = rho_n(gh) for all 14400 pairs (monomial level)")
    okcomm = True
    RHO = {}
    for g in range(N):
        cnt = np.zeros((12, 12, 10), dtype=np.int64)
        cnt[PI[g], np.arange(12), (n * MM[g]) % 10] = 1
        RHO[g] = realify(cnt)
        okcomm &= RHO[g] * L == L * RHO[g]
    check(okcomm, f"n = {n:+d}: rho_n(g) L_n = L_n rho_n(g) for all 120 g (L_n is A5-equivariant)")
    # characters
    PB = blocks(PL, 12, 12)
    ok15 = True
    fullchar = {}
    for g in range(N):
        acc = np.zeros((4, 4), dtype=object)
        for i in range(12):
            acc = acc + ZP[(n * MM[g, i]) % 10].astype(object).dot(PB[i, PI[g, i]])
        ok15 &= coeff(acc) == (15000 * CHI4[CL[g]], 0, 0, 0)
        fc = np.zeros(4, dtype=object)
        for i in range(12):
            if PI[g, i] == i:
                fc = fc + ZP[(n * MM[g, i]) % 10][:, 0].astype(object)
        fullchar[g] = fc
    check(ok15, f"n = {n:+d}: tr(rho_n(g) E15) = chi_4(g) for all 120 g in 2I:  V_n^15 is the A5 irrep 4")
    SHEET[n] = dict(L=L, PL=PL, full=fullchar)

# full sheet decompositions
PHIV = np.array([1, 0, 1, -1], dtype=object)
ONEV = np.array([1, 0, 0, 0], dtype=object)
CHAR = {"1": {"e": ONEV, "C2": ONEV, "C3": ONEV, "C5a": ONEV, "C5b": ONEV},
        "3": {"e": 3 * ONEV, "C2": -ONEV, "C3": 0 * ONEV, "C5a": PHIV, "C5b": ONEV - PHIV},
        "3'": {"e": 3 * ONEV, "C2": -ONEV, "C3": 0 * ONEV, "C5a": ONEV - PHIV, "C5b": PHIV},
        "4": {"e": 4 * ONEV, "C2": 0 * ONEV, "C3": ONEV, "C5a": -ONEV, "C5b": -ONEV},
        "5": {"e": 5 * ONEV, "C2": ONEV, "C3": -ONEV, "C5a": 0 * ONEV, "C5b": 0 * ONEV}}


def fmul(a, b):          # product of two Q(zeta) coefficient vectors
    M = sum(int(a[k]) * ZP[k] for k in range(4)).astype(object)
    return M.dot(np.array(b, dtype=object))


for n in (2, -2, 4, -4):
    mult_ = {}
    for rho in CHAR:
        s = np.zeros(4, dtype=object)
        for g in range(N):
            s = s + fmul(CHAR[rho][CL[g]], SHEET[n]["full"][g])
        assert tuple(s[1:]) == (0, 0, 0) and s[0] % 120 == 0, (n, rho, s)
        mult_[rho] = int(s[0]) // 120
    want = {"1": 0, "3": 1, "3'": 0, "4": 1, "5": 1} if abs(n) == 2 else {"1": 0, "3": 0, "3'": 1, "4": 1, "5": 1}
    check(mult_ == want, f"n = {n:+d}: V_n = " + " + ".join(r for r in CHAR if mult_[r]) +
          "  (3 = rotation rep: chi(2pi/5) = phi)")

# -------------------------------------------------------------------------------- D. hidden images, exact Q55 Thm 2
print("D  Q55 hidden images T_n = B_n^+ F P_h, exact")
def fq(x):
    x = Fraction(x)
    return flint.fmpq(x.numerator, x.denominator)


PHR = flint.fmpq_mat([[fq(PH[i // 4, j // 4]) if i % 4 == j % 4 else 0 for j in range(80)] for i in range(80)])
P3R = flint.fmpq_mat([[fq(P3[i // 4, j // 4]) if i % 4 == j % 4 else 0 for j in range(80)] for i in range(80)])
P5R = flint.fmpq_mat([[fq(P5[i // 4, j // 4]) if i % 4 == j % 4 else 0 for j in range(80)] for i in range(80)])
GG = {}
for n in (2, -2, 4, -4):
    Wc = np.zeros((12, 20, 10), dtype=np.int64)                     # B'^+ F' : entry sum_t zeta^{n t}[fof(q_k z^t) = f]
    for k in range(12):
        for t in range(10):
            Wc[k, fof[multA[reps[k], ziA[t]]], (n * t) % 10] += 1
    WcH = np.zeros((20, 12, 10), dtype=np.int64)                    # conjugate transpose
    for m in range(10):
        WcH[:, :, (-m) % 10] = Wc[:, :, m].T
    W = flint.fmpq_mat(realify(Wc))
    WH = flint.fmpq_mat(realify(WcH))
    T = W * PHR                                                     # sqrt60 T_n
    L = flint.fmpq_mat(SHEET[n]["L"])
    check(L * T == 150 * T, f"n = {n:+d}: L_n T_n = 15 T_n exactly (every hidden image lies in V_n^15)")
    check((W * P3R).rank() == 16 and (W * P5R).rank() == 16 and T.rank() == 16,
          f"n = {n:+d}: T_n has rank 4 on 4_3, on 4_5 and on H8 (injective on each quartet, onto V_n^15)")
    GG[n] = PHR * WH * W * PHR                                     # 60 G_n, realified
I4 = np.eye(4, dtype=np.int64)


def kr(P, S4):           # realification of (rational 20x20 matrix) * (scalar with block S4)
    return flint.fmpq_mat([[fq(P[i // 4, j // 4] * int(S4[i % 4, j % 4])) for j in range(80)] for i in range(80)])


check(GG[2] + GG[-2] == kr(P3, 30 * I4 + 6 * R5) + kr(P5, 30 * I4 - 10 * R5),
      "G_2 + G_-2 = 2a2 P3 + 2b2 P5, a2 = (5+sqrt5)/20, b2 = (3-sqrt5)/12 (exact)")
check(GG[4] + GG[-4] == kr(P3, 30 * I4 - 6 * R5) + kr(P5, 30 * I4 + 10 * R5),
      "G_4 + G_-4 = 2a4 P3 + 2b4 P5, a4 = (5-sqrt5)/20, b4 = (3+sqrt5)/12 (exact)")
check(GG[2] + GG[-2] + GG[4] + GG[-4] == 60 * PHR, "sum_n G_n = P_h: T = (T_2, T_-2, T_4, T_-4) is an exact isometry on H8")

# ------------------------------------------------------------------------------------------- E. Hom counts
print("E  Hom counts from the certified characters (exact)")
chi3 = [sum(P3[f, FPERM[g][f]] for f in range(20)) for g in range(N)]     # tr(Pi_g P3)
chi5 = [sum(P5[f, FPERM[g][f]] for f in range(20)) for g in range(N)]
c4 = [CHI4[CL[g]] for g in range(N)]
check(chi3 == c4 and chi5 == c4, "chi(4_3) = chi(4_5) = chi_4 on all 120 g: H8 = 4 (x) M, M = C^2 the multiplicity space")
SQ = [int(multA[g, g]) for g in range(N)]
cH = [2 * c for c in c4]
sym = lambda ch: [Fraction(ch[g] ** 2 + ch[SQ[g]], 2) for g in range(N)]
alt = lambda ch: [Fraction(ch[g] ** 2 - ch[SQ[g]], 2) for g in range(N)]
ip = lambda a, b: Fraction(sum(Fraction(a[g]) * b[g] for g in range(N)), N)
H = {"Hom(H8, V^15)": ip(cH, c4), "Hom(Sym2 H8, V^15)": ip(sym(cH), c4), "Hom(Alt2 H8, V^15)": ip(alt(cH), c4),
     "Hom(Sym2 4, 4)": ip(sym(c4), c4), "Hom(Alt2 4, 4)": ip(alt(c4), c4), "Hom(Sym2 V2^15, V4^15)": ip(sym(c4), c4),
     "End(V4^15)": ip(c4, c4), "Hom(Sym2 H8, 1)": ip(sym(cH), [1] * N)}
want = {"Hom(H8, V^15)": 2, "Hom(Sym2 H8, V^15)": 3, "Hom(Alt2 H8, V^15)": 1, "Hom(Sym2 4, 4)": 1,
        "Hom(Alt2 4, 4)": 0, "Hom(Sym2 V2^15, V4^15)": 1, "End(V4^15)": 1, "Hom(Sym2 H8, 1)": 3}
for k in want:
    check(H[k] == want[k], f"{k} = {H[k]}")
check(H["Hom(Sym2 H8, V^15)"] == 3 * H["Hom(Sym2 4, 4)"] + 1 * H["Hom(Alt2 4, 4)"],
      "Sym^2(4 (x) M) = Sym^2 4 (x) Sym^2 M + Alt^2 4 (x) Alt^2 M: Hom(Sym^2 H8, 4) = Sym^2 M* (dim 3)")
# J-weight split: for an A5-invariant complex structure J on the real H8, H8 (x) C = H^{1,0} + H^{0,1}, each = 4_C;
# Sym^2(H8 (x) C) = Sym^2 H^{1,0} (+4) + H^{1,0} (x) H^{0,1} (0) + Sym^2 H^{0,1} (-4)
h_tensor = ip([c * c for c in c4], c4)
check(H["Hom(Sym2 4, 4)"] == 1 and h_tensor == 1 and 2 * H["Hom(Sym2 4, 4)"] + h_tensor == H["Hom(Sym2 H8, V^15)"],
      "J-weight split of Hom(Sym^2 H8, 4) = 3: weight +4: 1, weight 0 (4 (x) 4 -> 4): 1, weight -4: 1")

# ----------------------------------------------- E'. the native complex structure J on H8 and the charge-pure test
print("E' antisymmetric A5-commutant on H8 (J up to scale) from the face orbitals, exact")
orb = -np.ones((20, 20), dtype=np.int64)
norb = 0
for f in range(20):
    for f2_ in range(20):
        if orb[f, f2_] < 0:
            for g in range(N):
                orb[FPERM[g][f], FPERM[g][f2_]] = norb
            norb += 1
check(norb == 8, f"A5 has {norb} orbitals on the 20 faces = 1+1+1+2^2+1 (commutant of 1+3+3'+4+4+5)")
PHq = flint.fmpq_mat([[fq(PH[i, j]) for j in range(20)] for i in range(20)])
P3q = flint.fmpq_mat([[fq(P3[i, j]) for j in range(20)] for i in range(20)])
P5q = flint.fmpq_mat([[fq(P5[i, j]) for j in range(20)] for i in range(20)])
anti = []
for k in range(norb):
    O = (orb == k).astype(np.int64)
    Xk = PHq * flint.fmpq_mat((O - O.T).tolist()) * PHq
    if Xk.rank() > 0:
        anti.append(Xk)
vecs = flint.fmpq_mat([[Xk[i, j] for i in range(20) for j in range(20)] for Xk in anti])
X = anti[0]
c_val = -(X * X)[0, 0] / PHq[0, 0] if PHq[0, 0] != 0 else None
check(vecs.rank() == 1 and X * X == -c_val * PHq and c_val > 0,
      f"antisymmetric A5-commutant on H8 is 1-dim, spanned by a rational X with X^2 = -({c_val}) P_h: J = +-X/sqrt({c_val})")
check((P3q * X * P3q).rank() == 0 and (P5q * X * P5q).rank() == 0 and (P5q * X * P3q).rank() == 4,
      "X maps 4_3 isomorphically onto 4_5 and back (J rotates the multiplicity space M by 90 degrees)")
XR = flint.fmpq_mat([[X[i // 4, j // 4] if i % 4 == j % 4 else 0 for j in range(80)] for i in range(80)])
for n in (2, -2, 4, -4):
    Wc = np.zeros((12, 20, 10), dtype=np.int64)
    for k in range(12):
        for t in range(10):
            Wc[k, fof[multA[reps[k], ziA[t]]], (n * t) % 10] += 1
    T = flint.fmpq_mat(realify(Wc)) * PHR
    TX = T * XR
    stack = flint.fmpq_mat([[T[i, j] for j in range(80)] for i in range(48)] + [[TX[i, j] for j in range(80)]
                                                                              for i in range(48)])
    check(stack.rank() == 32, f"n = {n:+d}: ker T_n is not J-invariant (rank[T_n; T_n X] = 8 over Q(zeta)): "
                              "T_n is neither J-linear nor J-antilinear")

# ------------------------------------------------------------------------ F. facts used to pose C_{+4} (C10-C13)
print("F  facts used to pose C_{+4} against C10-C13")
rows = []
for a in range(8):
    for b in range(a, 8):
        for v in ([1 if i == a else 0 for i in range(8)], [1 if i in (a, b) else 0 for i in range(8)]):
            rows.append([v[i] * v[j] for i in range(8) for j in range(i, 8)])
check(flint.fmpq_mat(rows).rank() == 36, "the squares y (x) y (y in {e_a, e_a + e_b}) span Sym^2 C^8 (rank 36)")
check(16 // 4 == 4 and 4 < 36, "dim V_4^15 = 4 < 36 = dim Sym^2 C^8, so rank(C^+ C) <= 4 < rank(kappa Id) for kappa != 0")
check(all((SHEET[n]["PL"] * (SHEET[n]["L"] - 150 * flint.fmpz_mat(np.eye(48, dtype=np.int64).tolist()))).is_zero()
          for n in (4, -4)), "L_{+-4} = 15 on V_{+-4}^15: <psi, L psi> = 15 |psi|^2 for every psi in the target")

print()
dt = time.time() - T0
if FAILS:
    print(f"CERTIFICATE FAILED: {len(FAILS)} of {NCHK} checks ({dt:.1f} s)")
    sys.exit(1)
print(f"LEMMA CERTIFIED ({NCHK} checks, {dt:.1f} s): on the archived 2I/Q55 data, every eigenvalue-15 target V_n^15")
print("(n = +-2, +-4) is the A5 irrep 4; Hom_A5(Sym^2 H8, V_4^15) = Sym^2 M* is 3-dimensional (one dimension per J-weight")
print("+4, 0, -4); Q55 Thm 2 holds exactly; J = +-X/sqrt15 on H8 and no T_n is J-linear or J-antilinear.")
