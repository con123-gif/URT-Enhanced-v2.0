#!/usr/bin/env python3
"""s1 · P1.4 · LEMMA certificate: the native fibre-Fourier charge shifter Y_1 on the Q55 Hopf sheets.

Adopted by the LEAD DIRECTIVE of 2026-12-13 08:30 (explorer proposal 2026-12-13_mckay_quiver.md, T9) and rebuilt here
from the ARCHIVED 2I (research_archive/2026-11-12_hopf_charged_carrier/hopf_charged_carrier.py, the Q55 carrier),
exactly over Z[zeta] / Q(zeta), zeta = e^{2 pi i/10}.  Nothing from the source (H64, H8, faces) is used.

Objects (Q55 conventions).  2I = the 120 archived icosians.  (R_s f)(q) = f(q s) is right translation; (lam_g f)(q) =
f(g^-1 q) is left translation, the A5 action (-1 acts by (-1)^n on V_n).  z = the archived fibre generator (Re z =
phi/2, order 10).  V_n = {f : f(q z) = zeta^-n f(q)} = im P_n, P_n = (1/10) sum_k zeta^{nk} R_{z^k} (the archived Pn).
C_phi = the 12 icosians with Re = phi/2, A = sum_{c in C_phi} R_c (Q55's A_600), L_600 = 12 - A, and
V_n^15 = ker(L_600 - 15) in V_n.  Conjugation by z permutes C_phi; for an orbit O with base point s_0 and
s_j = z^j s_0 z^-j, the fibre-Fourier modes are Y_m(O) = sum_{j=0}^{4} zeta^{2mj} R_{s_j}  (m mod 5).

Parts
  A  anchor: the archived 2I, multiplication table = exact quaternion product, z, C_phi a conjugacy class.
  B  Z[zeta] arithmetic, complex conjugation, exact inverse and exact rank over Q(zeta).
  C  the edges at 1: z-conjugation orbits of C_phi are {z}, {z^-1}, O_a, O_b; each 5-orbit lifts the base pentagon.
  D  sheets: dim V_n = 12; the minimal polynomial of A on the even sheets; dim V_n^15 = 4 (n = +-2, +-4), 0 (n = 0).
  E  THE LEMMA: Y_1 = Y_1(O_a) maps V_2 -> V_4, commutes with all 120 left translations (so with the 60 rotations of
     A5 = 2I/{+-1}, which is how 2I acts on even sheets) and with A; Y_1^dag Y_1 = (10 - 5 phi) 1 on V_2^15 and
     Y_1 Y_1^dag = (10 - 5 phi) 1 on V_4^15 (vector identities, exact); so Y_1 : V_2^15 -> V_4^15 is an A5-isomorphism,
     (phi/sqrt5) Y_1 is unitary there, and 10 - 5 phi = 5/phi^2.  Orbit and base point enter only by a 5th root of 1.
     Y_m(O) P_n = 5 P_{n+2m} R_s P_n for any edge s of O (up to that root of unity), and P_n' R_s P_n = 0 for n' - n
     odd: the Y_m are exactly the charge blocks of the right translation along ONE 600-cell edge (no weight chosen).
  F  the complete fibre-Fourier table on the 15 sector: for m = 0..4, both orbits, n = +-2, +-4, Y_m(O)^dag Y_m(O) =
     lambda 1 on V_n^15 (exact), the zero channels, the Parseval sum rule sum_m lambda = 25, and the three-value
     symmetric pattern (5 for n' = +-n, 5/phi^2 same sign, 5 phi^2 opposite sign).
  G  the rest of the sheet: on V_2, Y_1 kills the 3-part and maps the 5-part to V_4 with its own scalar.
No fitted or measured input, no random matrix.  delta* and delta_cl do not enter.  Exits non-zero on any failure.
Run from this folder: python certificate.py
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
print("A  archived original hopf_charged_carrier.py -> exact 2I (as in P1.4a-e)")
with contextlib.redirect_stdout(io.StringIO()):
    DAT = runpy.run_path(str(ARCH))
Gf = np.asarray(DAT["G"], dtype=float)
multA = np.asarray(DAT["mult"], dtype=np.int64)
ziA = [int(t) for t in DAT["zi"]]
vof = np.asarray(DAT["vof"], dtype=np.int64)
N = 120
S5F = 5 ** 0.5
PHIF = (1 + S5F) / 2
CAND = {(0, 0): 0.0, (2, 0): 0.5, (-2, 0): -0.5, (4, 0): 1.0, (-4, 0): -1.0,
        (1, 1): PHIF / 2, (-1, -1): -PHIF / 2, (-1, 1): 1 / (2 * PHIF), (1, -1): -1 / (2 * PHIF)}


def exact_coord(x):
    hits = [k for k, v in CAND.items() if abs(v - x) < 1e-9]
    assert len(hits) == 1, x
    return hits[0]


EX = [tuple(exact_coord(float(c)) for c in row) for row in Gf]     # coordinate (a, b) = (a + b sqrt5)/4


def zm5(x, y):
    return (x[0] * y[0] + 5 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def qprod(p, q):
    s = lambda *t: (sum(u[0] for u in t), sum(u[1] for u in t))      # noqa: E731
    n = lambda u: (-u[0], -u[1])                                      # noqa: E731
    a, b = p, q
    raw = (s(zm5(a[0], b[0]), n(zm5(a[1], b[1])), n(zm5(a[2], b[2])), n(zm5(a[3], b[3]))),
           s(zm5(a[0], b[1]), zm5(a[1], b[0]), zm5(a[2], b[3]), n(zm5(a[3], b[2]))),
           s(zm5(a[0], b[2]), zm5(a[2], b[0]), zm5(a[3], b[1]), n(zm5(a[1], b[3]))),
           s(zm5(a[0], b[3]), zm5(a[3], b[0]), zm5(a[1], b[2]), n(zm5(a[2], b[1]))))
    assert all(c[0] % 4 == 0 and c[1] % 4 == 0 for c in raw)
    return tuple((c[0] // 4, c[1] // 4) for c in raw)


IDX = {e: i for i, e in enumerate(EX)}
check(len(IDX) == N and all((sum(zm5(c, c)[0] for c in e), sum(zm5(c, c)[1] for c in e)) == (16, 0) for e in EX),
      "the 120 archived icosians are distinct exact unit quaternions with coordinates in Z[sqrt5]/4")
check(all(IDX.get(qprod(EX[i], EX[j]), -1) == multA[i, j] for i in range(N) for j in range(N)),
      "the archived multiplication table is the exact quaternion product (14400 entries): G = 2I")
ONE = IDX[((4, 0), (0, 0), (0, 0), (0, 0))]
MONE = IDX[((-4, 0), (0, 0), (0, 0), (0, 0))]
INV = np.array([int(np.where(multA[g] == ONE)[0][0]) for g in range(N)])
z = ziA[1]
check(EX[z][0] == (1, 1) and ziA[0] == ONE and all(multA[ziA[k], z] == ziA[(k + 1) % 10] for k in range(10))
      and len(set(ziA)) == 10 and ziA[5] == MONE, "archived zi = <z>: Re z = phi/2, z^k in order, order 10, z^5 = -1")
CPHI = [i for i in range(N) if EX[i][0] == (1, 1)]
check(len(CPHI) == 12 and all(sorted(int(multA[multA[g, c], INV[g]]) for c in CPHI) == CPHI for g in range(N)),
      "C_phi (the 12 icosians with Re = phi/2) is a conjugacy class: A = sum R_c commutes with all left and right "
      "translations")

# --------------------------------------------------------------------------------------------- B. Q(zeta) arithmetic
print("B  Z[zeta] arithmetic, zeta = e^{2 pi i/10} (basis 1, zeta, zeta^2, zeta^3; zeta^4 = zeta^3 - zeta^2 + zeta - 1)")


def zeta_shift(v):
    return np.array([-v[3], v[0] + v[3], v[1] - v[3], v[2] + v[3]], dtype=object)


ZC = [np.array([1, 0, 0, 0], dtype=object)]
for _ in range(9):
    ZC.append(zeta_shift(ZC[-1]))


def mulmat(c):
    """4x4 matrix of multiplication by c on coefficient vectors"""
    cols = [np.asarray(c, dtype=object)]
    for _ in range(3):
        cols.append(zeta_shift(cols[-1]))
    return np.array(cols, dtype=object).T


ZMT = [mulmat(ZC[k]).T for k in range(10)]          # f.dot(ZMT[k]) = zeta^k f for f of shape (..., 4)


def smul(c, f):
    return np.asarray(f, dtype=object).dot(mulmat(c).T)


def zmul(f, g):
    """pointwise product over Q(zeta) of arrays (..., 4); the result is ALWAYS an object array of Python ints or
    Fractions (np.stack of Python scalars would silently give a fixed-width int64 array)"""
    f = np.asarray(f, dtype=object)
    g = np.asarray(g, dtype=object)
    c = [sum(f[..., i] * g[..., k - i] for i in range(max(0, k - 3), min(3, k) + 1)) for k in range(7)]
    out = np.empty(np.broadcast(f[..., 0], g[..., 0]).shape + (4,), dtype=object)
    out[..., 0] = c[0] - c[4] - c[5]
    out[..., 1] = c[1] + c[4] - c[6]
    out[..., 2] = c[2] - c[4]
    out[..., 3] = c[3] + c[4]
    return out


def exact_types(f):
    return all(type(x) in (int, Fraction) for x in np.asarray(f, dtype=object).ravel())


check(all((zmul(ZC[a], ZC[b]) == ZC[(a + b) % 10]).all() for a in range(10) for b in range(10))
      and (ZC[5] == np.array([-1, 0, 0, 0], dtype=object)).all()
      and all((smul(ZC[a], ZC[b]) == ZC[(a + b) % 10]).all() for a in range(10) for b in range(10)),
      "Q(zeta) = Q[x]/(x^4 - x^3 + x^2 - x + 1): zeta^a zeta^b = zeta^(a+b), zeta^5 = -1 (both product routines)")
GAL = {k: np.array([ZC[(k * j) % 10] for j in range(4)], dtype=object).T for k in (1, 3, 7, 9)}


def gal(v, k):
    return np.asarray(v, dtype=object).dot(GAL[k].T)


def conj(v):                       # complex conjugation = zeta -> zeta^9 = zeta^-1
    return gal(v, 9)


def zinv(v):
    num = zmul(zmul(gal(v, 3), gal(v, 7)), gal(v, 9))
    nrm = zmul(v, num)
    assert exact_types(v) and exact_types(num) and exact_types(nrm), "non-exact integer type in zinv"
    assert all(x == 0 for x in nrm[1:]) and nrm[0] != 0
    return np.array([Fraction(x) / nrm[0] for x in num], dtype=object)


def to_c(v):
    return sum(float(v[k]) * cmath.exp(2j * cmath.pi * k / 10) for k in range(4))


def iszero(f):
    return not any(x != 0 for x in np.asarray(f, dtype=object).ravel())


def same(f, g):
    return iszero(np.asarray(f, dtype=object) - np.asarray(g, dtype=object))


PHI = ZC[1] + ZC[9]
ONEZ = ZC[0]
LAM = 10 * ONEZ - 5 * PHI
check((PHI == np.array([1, 0, 1, -1], dtype=object)).all() and same(zmul(PHI, PHI), PHI + ONEZ)
      and abs(to_c(PHI) - PHIF) < 1e-12,
      "phi = zeta + zeta^-1 = 1 + zeta^2 - zeta^3, phi^2 = phi + 1, and it is the archived +phi under zeta = e^{2 pi i/10}")
check(same(zmul(LAM, PHI + ONEZ), 5 * ONEZ) and same(conj(LAM), LAM),
      "lambda := 10 - 5 phi is real and lambda * phi^2 = 5, i.e. lambda = 5/phi^2 exactly")
check(exact_types(zmul(ZC[3], ZC[4])) and exact_types(zmul(10 ** 30 * ZC[1], 10 ** 30 * ZC[2]))
      and same(zmul(zinv(PHI), PHI), ONEZ) and same(zmul(zinv(LAM), LAM), ONEZ),
      "single-element products stay Python ints/Fractions even past 64 bits; exact inverses: phi^-1 phi = lambda^-1 lambda = 1")


def qphi(x):
    """a real element of Q(zeta) as (a, b) meaning a + b phi (asserts realness)"""
    x = np.asarray(x, dtype=object)
    assert x[1] == 0 and x[3] == -x[2], x
    return (Fraction(x[0] - x[2]), Fraction(x[2]))


def fmt_qphi(ab):
    a, b = ab
    return "%s %s %s phi" % (a, "+" if b >= 0 else "-", abs(b))


def herm(f, g):
    """<f, g> = sum_q conj(f(q)) g(q), an element of Q(zeta)"""
    return zmul(conj(f), g).sum(axis=0)


def rank_exact(vecs):
    """exact rank over the field Q(zeta) (Gaussian elimination with exact inverses)"""
    rows = [np.array(v, dtype=object).copy() for v in vecs]
    if not rows:
        return 0
    r = 0
    for col in range(rows[0].shape[0]):
        piv = next((i for i in range(r, len(rows)) if any(x != 0 for x in rows[i][col])), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        rows[r] = smul(zinv(rows[r][col]), rows[r])
        for i in range(r + 1, len(rows)):
            if any(x != 0 for x in rows[i][col]):
                rows[i] = rows[i] - smul(rows[i][col].copy(), rows[r])
        r += 1
        if r == len(rows):
            break
    return r


# ------------------------------------------------------------------------------------------- operators on C(2I)
def R(s, f):                      # (R_s f)(q) = f(q s)
    return f[multA[:, s]]


def lam(g, f):                    # (lam_g f)(q) = f(g^-1 q): the A5 action
    return f[multA[INV[g], :]]


def Aop(f):                       # Q55's A_600 = sum_{c in C_phi} R_c
    out = R(CPHI[0], f)
    for c in CPHI[1:]:
        out = out + R(c, f)
    return out


def P10(n, f):                    # 10 P_n f = sum_k zeta^{nk} f(q z^k)
    out = R(ziA[0], f).dot(ZMT[0])
    for k in range(1, 10):
        out = out + R(ziA[k], f).dot(ZMT[(n * k) % 10])
    return out


def charge_ok(n, f):              # f(q z) = zeta^-n f(q)
    return same(R(z, f), f.dot(ZMT[(-n) % 10]))


def delta(q):
    v = np.zeros((N, 4), dtype=object)
    v[q, 0] = 1
    return v


def Y(orb, m, f):                 # Y_m(O) = sum_j zeta^{2mj} R_{s_j}
    out = R(orb[0], f)
    for j in range(1, 5):
        out = out + R(orb[j], f).dot(ZMT[(2 * m * j) % 10])
    return out


def Yd(orb, m, f):                # its l2-adjoint: sum_j zeta^{-2mj} R_{s_j^-1} (R_s is a permutation, R_s^dag = R_{s^-1})
    out = R(INV[orb[0]], f)
    for j in range(1, 5):
        out = out + R(INV[orb[j]], f).dot(ZMT[(-2 * m * j) % 10])
    return out


# ------------------------------------------------------------------------------------- C. the 600-cell edges at 1
print("C  the 12 edges at 1 under conjugation by the fibre generator z")


def conj_z(s):
    return int(multA[multA[z, s], INV[z]])


orbits, left = [], set(CPHI)
while left:
    s0 = min(left)
    orb = [s0]
    t = conj_z(s0)
    while t != s0:
        orb.append(t)
        t = conj_z(t)
    orbits.append(orb)
    left -= set(orb)
check(sorted(len(o) for o in orbits) == [1, 1, 5, 5] and {o[0] for o in orbits if len(o) == 1} == {ziA[1], ziA[9]},
      "z-conjugation splits C_phi into the fibre edges {z}, {z^-1} and two 5-orbits O_a, O_b; so "
      "A = R_z + R_z^-1 + Y_0(O_a) + Y_0(O_b)")
OA, OB = sorted([o for o in orbits if len(o) == 5], key=lambda o: o[0])
print("     base points (lowest archived index): O_a from icosian %d, O_b from icosian %d" % (OA[0], OB[0]))
v1 = int(vof[ONE])
check(vof[ziA[1]] == v1 and vof[ziA[9]] == v1 and len({int(vof[s]) for s in OA}) == 5
      and {int(vof[s]) for s in OA} == {int(vof[s]) for s in OB} and v1 not in {int(vof[s]) for s in OA},
      "Hopf projection (archived vof): the fibre edges stay over the base vertex of 1; each 5-orbit maps bijectively "
      "onto the same 5 base neighbours (O_a, O_b are the two lifts of the base pentagon)")
check(all(same(Y(OA, 0, delta(q)) + Y(OB, 0, delta(q)) + R(ziA[1], delta(q)) + R(ziA[9], delta(q)), Aop(delta(q)))
              for q in range(N)),
      "A = R_z + R_z^-1 + Y_0(O_a) + Y_0(O_b) on all 120 delta functions")

# -------------------------------------------------------------------------------------------------- D. the sheets
print("D  the Hopf sheets V_n and their L_600 = 15 sectors")
reps, seen = [], set()
for q in range(N):
    if q in seen:
        continue
    reps.append(q)
    seen.update(int(multA[q, ziA[k]]) for k in range(10))
check(len(reps) == 12, "12 cosets q<z> (the 12 base vertices)")
VB = {n: [P10(n, delta(r)) for r in reps] for n in range(10)}
check(all(all(charge_ok(n, b) for b in VB[n]) for n in range(10))
      and all(VB[n][i][reps[i], 0] == 1 and all(VB[n][i][reps[k]].tolist() == [0, 0, 0, 0] for k in range(12) if k != i)
              for n in range(10) for i in range(12)),
      "b_r = 10 P_n delta_r (r a coset representative) lie in V_n, b_r(r) = 1, b_r(r') = 0: a basis, dim V_n = 12, and "
      "f = sum_r f(r) b_r for f in V_n")


def mp_even(f):                   # (A - 12) A (A + 3)(A^2 - 4A - 16) f
    g = Aop(f)
    g = Aop(g) - 4 * g - 16 * f
    g = Aop(g) + 3 * g
    g = Aop(g)
    return Aop(g) - 12 * g


def F15(f):                       # 225 E15 f, E15 = (A - 12) A (A^2 - 4A - 16)/225 on even sheets
    g = Aop(f)
    g = Aop(g) - 4 * g - 16 * f
    g = Aop(g)
    return Aop(g) - 12 * g


def F0(f):                        # 576 E0 f (A = 0 part, type 5)
    g = Aop(f)
    g = Aop(g) - 4 * g - 16 * f
    g = Aop(g) + 3 * g
    return Aop(g) - 12 * g


def F3(f):                        # (A - 12) A (A + 3) f: kills the 4-, 5- and 1-parts (type 3 or 3' survives)
    g = Aop(f) + 3 * f
    g = Aop(g)
    return Aop(g) - 12 * g


check(all(all(iszero(mp_even(b)) for b in VB[n]) for n in (0, 2, 4, 6, 8)),
      "on every even sheet A satisfies (x - 12) x (x + 3)(x^2 - 4x - 16) = 0 (roots 12, 0, -3, 2 +- 2 sqrt5, distinct), so "
      "E15 = (A - 12) A (A^2 - 4A - 16)/225 is the spectral projector onto L_600 = 15")
TR = {n: sum((F15(VB[n][i])[reps[i]] for i in range(12)), np.zeros(4, dtype=object)) for n in (0, 2, 4, 6, 8)}
check(all(TR[n].tolist() == [900, 0, 0, 0] for n in (2, 4, 6, 8)) and TR[0].tolist() == [0, 0, 0, 0],
      "trace(E15 on V_n) = 4 for n = +-2, +-4 and 0 for n = 0 (exact): dim V_n^15 = 4 (Q55's 15 [4]), V_0^15 = 0")
B15 = {}
for n in (2, 4, 6, 8):
    chosen = []
    for b in VB[n]:
        cand = F15(b)
        if rank_exact(chosen + [cand]) > len(chosen):
            chosen.append(cand)
        if len(chosen) == 4:
            break
    B15[n] = chosen
check(all(len(B15[n]) == 4 for n in B15) and all(same(Aop(v), -3 * v) and charge_ok(n, v) and exact_types(v)
                                                  for n in B15 for v in B15[n]),
      "4 exactly independent vectors (exact rank over Q(zeta)) with A = -3 in each V_n, n = +-2, +-4: a basis of V_n^15")

# --------------------------------------------------------------------------------------------------- E. the lemma
print("E  THE LEMMA: Y_1 = Y_1(O_a) : V_2^15 -> V_4^15")
Y1 = lambda f: Y(OA, 1, f)        # noqa: E731
Y1d = lambda f: Yd(OA, 1, f)      # noqa: E731
check(all(charge_ok(4, Y1(b)) for b in VB[2]) and all(charge_ok(2, Y1d(b)) for b in VB[4]),
      "Y_1 maps V_2 into V_4 and Y_1^dag maps V_4 into V_2 (all 12 basis vectors, exact)")
check(all(same(lam(MONE, b), b) for n in (2, 4) for b in VB[n]),
      "-1 acts trivially on V_2 and V_4: the left 2I action on them is the action of A5 = 2I/{+-1}")
check(all(same(lam(g, Y1(v)), Y1(lam(g, v))) for g in range(N) for v in B15[2]),
      "lam_g Y_1 = Y_1 lam_g on V_2^15 for all 120 g in 2I, i.e. for all 60 rotations of A5 (exact)")
check(all(same(Aop(Y1(b)), Y1(Aop(b))) for b in VB[2]), "A Y_1 = Y_1 A on all of V_2 (exact)")
IMG = [Y1(v) for v in B15[2]]
check(all(charge_ok(4, w) and same(Aop(w), -3 * w) for w in IMG), "so Y_1 maps V_2^15 into V_4^15 (L_600 = 15 kept)")
check(all(same(herm(Y1(v), w), herm(v, Y1d(w))) for v in B15[2] for w in B15[4]),
      "<Y_1 v, w> = <v, Y_1^dag w> for v in V_2^15, w in V_4^15 (the adjoint is the l2 adjoint on C(2I))")
check(all(same(Y1d(Y1(v)), zmul(LAM, v)) for v in B15[2]),
      "Y_1^dag Y_1 v = (10 - 5 phi) v for every basis vector of V_2^15: Y_1^dag Y_1 = (5/phi^2) 1 on V_2^15")
check(all(same(Y1(Y1d(w)), zmul(LAM, w)) for w in B15[4]),
      "Y_1 Y_1^dag w = (10 - 5 phi) w for every basis vector of V_4^15: Y_1 Y_1^dag = (5/phi^2) 1 on V_4^15")
check(rank_exact(IMG) == 4,
      "rank Y_1|V_2^15 = 4 (exact): Y_1 : V_2^15 -> V_4^15 is an A5-equivariant isomorphism, (phi/sqrt5) Y_1 is unitary")
print("     lambda = 10 - 5 phi = 5/phi^2 = %.12f" % to_c(LAM).real)
ratio = [k for k in range(10) if all(same(Y(OB, 1, v), Y1(v).dot(ZMT[k])) for v in B15[2])]
check(len(ratio) == 1 and ratio[0] % 2 == 0,
      "Y_1(O_b) = zeta^%s Y_1(O_a) on V_2^15 (exact): the two lifts of the base pentagon give the same map up to a "
      "5th root of unity" % ratio)
check(all(same(Y(o[1:] + o[:1], 1, v), Y(o, 1, v).dot(ZMT[8])) for o in (OA, OB) for v in B15[2]),
      "moving the base point s_0 -> z s_0 z^-1 multiplies Y_1 by zeta^-2 (a 5th root of unity), for both orbits")
check(all(same(P10(4, R(o[j], b)), 2 * Y(o, 1, b).dot(ZMT[(-2 * j) % 10]))
          for o in (OA, OB) for j in range(5) for b in VB[2]),
      "for each of the 10 non-fibre edges s = s_j at 1: P_4 R_s P_2 = (1/5) zeta^(-2j) Y_1(O) on all of V_2, i.e. Y_1 is "
      "5 x the charge-2 -> 4 block of the right translation along ONE 600-cell edge (no Fourier weight is chosen)")
gen_ok = True
for o in (OA, OB):
    for n in range(10):
        b = VB[n][0]
        Ym = [Y(o, m, b) for m in range(5)]
        for j in range(5):
            Rb = R(o[j], b)
            for n2 in range(10):
                d = (n2 - n) % 10
                rhs = (2 * Ym[d // 2].dot(ZMT[(-d * j) % 10])) if d % 2 == 0 else np.zeros((N, 4), dtype=object)
                gen_ok = gen_ok and same(P10(n2, Rb), rhs)
cyc = all(same(lam(int(multA[r, INV[reps[0]]]), VB[n][0]), VB[n][i]) for n in range(10) for i, r in enumerate(reps))
check(gen_ok and cyc,
      "for all ten non-fibre edges s_j and all n, n' mod 10: 10 P_n' R_{s_j} P_n = 2 zeta^(-2mj) Y_m(O) P_n if n' - n = 2m, "
      "and 0 if n' - n is odd, on the vector b_{r_0} of V_n; both sides commute with left translations and "
      "lam_{r r_0^-1} b_{r_0} = b_r for every basis vector b_r (all n), so these are operator identities on V_n: the "
      "Y_m are exactly the charge blocks of one edge step")
check(all(iszero(Y(o, 4, v)) for o in (OA, OB) for v in B15[2]),
      "Y_-1 = Y_4 kills V_2^15 for both orbits (it would land on V_0, which has no L_600 = 15 part)")

# --------------------------------------------------------------------------- F. the fibre-Fourier table, 15 sector
print("F  all fibre-Fourier modes on the 15 sector: Y_m(O)^dag Y_m(O) on V_n^15, n = +-2, +-4, m = 0..4, both orbits")
CH = {2: "+2", 4: "+4", 6: "-4", 8: "-2"}
TABLE = {}
table_ok = True
for n in (2, 4, 6, 8):
    for oname, o in (("a", OA), ("b", OB)):
        for m in range(5):
            n2 = (n + 2 * m) % 10
            imgs = [Y(o, m, v) for v in B15[n]]
            if n2 == 0:
                ok = all(iszero(w) for w in imgs)
                TABLE[(n, oname, m)] = (Fraction(0), Fraction(0))
            else:
                lv = qphi(zmul(herm(imgs[0], imgs[0]), zinv(herm(B15[n][0], B15[n][0]))))
                lz = lv[0] * ONEZ + lv[1] * PHI
                ok = (all(charge_ok(n2, w) and same(Aop(w), -3 * w) for w in imgs)
                      and all(same(Yd(o, m, w), zmul(lz, v)) for w, v in zip(imgs, B15[n])))
                TABLE[(n, oname, m)] = lv
            table_ok = table_ok and ok
check(table_ok, "every Y_m(O) maps V_n^15 into V_{n+2m}^15 and Y_m(O)^dag Y_m(O) = lambda_{m,n,O} 1 there (exact, all "
                "4 basis vectors, 40 channels); the channel into V_0 is zero")
for n in (2, 4, 6, 8):
    for oname in ("a", "b"):
        print("     V_%s^15, O_%s:  " % (CH[n], oname)
              + "  ".join("m=%d -> V_%s: %s" % (m, CH.get((n + 2 * m) % 10, "0"), fmt_qphi(TABLE[(n, oname, m)]))
                          for m in range(5)))
check(all(sum(TABLE[(n, o, m)][0] for m in range(5)) == 25 and sum(TABLE[(n, o, m)][1] for m in range(5)) == 0
          for n in (2, 4, 6, 8) for o in ("a", "b")),
      "Parseval: sum_m lambda_{m,n,O} = 25 for every n and O (sum_m Y_m^dag Y_m = 25 on C(2I))")
TM = {}
for n in (2, 4, 6, 8):
    for m in range(5):
        if (n + 2 * m) % 10:
            TM[(n, (n + 2 * m) % 10)] = TABLE[(n, "a", m)]
SGN = {2: 1, 4: 1, 6: -1, 8: -1}
MOD = {2: 2, 4: 4, 6: 4, 8: 2}


def expect(n, n2):
    if MOD[n] == MOD[n2]:
        return (5, 0)                                   # n' = n or n' = -n
    return (10, -5) if SGN[n] == SGN[n2] else (5, 5)   # 5/phi^2 (same sign) or 5 phi^2 (opposite sign)


check(len(TM) == 16 and all(TM[(a, b)] == TM[(b, a)] for a, b in TM) and all(TM[k] == expect(*k) for k in TM),
      "the 4 x 4 transition-norm matrix lambda(n -> n') on charges +2, +4, -4, -2 is symmetric with exactly three "
      "values: 5 if n' = +-n; 5/phi^2 if same sign, other modulus (+2 <-> +4, -2 <-> -4); 5 phi^2 if opposite sign, "
      "other modulus (+2 <-> -4, -2 <-> +4)")
check(TABLE[(2, "a", 1)] == (10, -5) and TABLE[(2, "b", 1)] == (10, -5),
      "the lemma's channel V_2^15 -> V_4^15 has lambda = 10 - 5 phi for both orbits")
check(all(TABLE[(n, "a", m)] == TABLE[(n, "b", m)] for n in (2, 4, 6, 8) for m in range(5)),
      "every lambda_{m,n,O} is the same for O_a and O_b")
mu_ok = True
for n in (2, 4, 6, 8):
    for o in (OA, OB):
        v = B15[n][0]
        q0 = next(q for q in range(N) if any(x != 0 for x in v[q]))
        mu = zmul(Y(o, 0, v)[q0], zinv(v[q0]))
        mu_ok = mu_ok and all(same(Y(o, 0, w), zmul(mu, w)) for w in B15[n])
    side = -3 * ONEZ - ZC[n % 10] - ZC[(-n) % 10]
    mu_ok = mu_ok and all(same(Y(OA, 0, w) + Y(OB, 0, w), zmul(side, w)) for w in B15[n])
check(mu_ok, "Y_0(O) is a scalar on each V_n^15, and Y_0(O_a) + Y_0(O_b) = -3 - (zeta^n + zeta^-n) there "
             "(A = -3 minus the fibre edges R_z + R_z^-1 = zeta^n + zeta^-n)")

# --------------------------------------------------------------------------------------- G. the rest of the sheet
print("G  Y_1 on the whole sheet V_2 = 3 + 4 + 5")
P3IMG = [F3(b) for b in VB[2]]
P5B = []
for b in VB[2]:
    cand = F0(b)
    if rank_exact(P5B + [cand]) > len(P5B):
        P5B.append(cand)
    if len(P5B) == 5:
        break
TR0 = sum((F0(VB[2][i])[reps[i]] for i in range(12)), np.zeros(4, dtype=object))
check(rank_exact(P3IMG) == 3 and all(iszero(Aop(Aop(w)) - 4 * Aop(w) - 16 * w) for w in P3IMG)
      and TR0.tolist() == [576 * 5, 0, 0, 0] and len(P5B) == 5 and all(iszero(Aop(w)) for w in P5B),
      "V_2 = (A^2 - 4A - 16 = 0 part, dim 3) + (A = -3, dim 4) + (A = 0, dim 5), exact ranks and trace")
P3IMG4 = [F3(b) for b in VB[4]]
check(all(same(Aop(w), zmul(4 * PHI, w)) for w in P3IMG) and rank_exact(P3IMG4) == 3
      and all(same(Aop(w), zmul(4 * ONEZ - 4 * PHI, w)) for w in P3IMG4),
      "the 3-dim part of V_2 has A = 4 phi; the 3-dim part of V_4 has A = 4 - 4 phi (exact): V_4 has no A = 4 phi vector")
check(all(iszero(Y1(w)) for w in P3IMG),
      "so Y_1 (which commutes with A) kills the 3-part of V_2 (executed directly)")
w0 = P5B[0]
l5 = qphi(zmul(herm(Y1(w0), Y1(w0)), zinv(herm(w0, w0))))
l5z = l5[0] * ONEZ + l5[1] * PHI
check(all(same(Y1d(Y1(w)), zmul(l5z, w)) for w in P5B) and l5 != (0, 0) and all(iszero(Aop(Y1(w))) for w in P5B),
      "on the 5-part Y_1^dag Y_1 = %s (exact, non-zero): the 5-part maps isomorphically onto the 5-part of V_4"
      % fmt_qphi(l5))
check(rank_exact([Y1(b) for b in VB[2]]) == 9,
      "rank Y_1|V_2 = 9 = 4 + 5 (exact): ker Y_1|V_2 is exactly the 3-part; Y_1 is not a multiple of an isometry on V_2 "
      "(norms 5/phi^2 on the 4-part, %s on the 5-part)" % fmt_qphi(l5))

# ------------------------------------------------------------------------------------------------------- verdict
dt = time.time() - T0
print()
if FAILS:
    print("FAILED: %d of %d checks" % (len(FAILS), NCHK))
    for f in FAILS:
        print("  - " + f)
    sys.exit(1)
print("LEMMA CERTIFIED (%d checks, %.1f s), exact over Q(zeta_10) on the archived 2I (Q55 carrier):" % (NCHK, dt))
print("  Y_1 = sum_{j=0}^{4} zeta^{2j} R_{z^j s_0 z^-j} (one z-orbit of 600-cell edges at 1) maps V_2^15 onto V_4^15,")
print("  commutes with A5 and with L_600, and Y_1^dag Y_1 = 10 - 5 phi = 5/phi^2 on V_2^15 (Y_1 Y_1^dag likewise on V_4^15).")
print("  Orbit and base point change it only by a 5th root of unity; the full 15-sector table obeys sum_m lambda = 25.")
print("  Not used or claimed: the source (H64/H8), C3', any link field or Ward identity, C10-C13.")
