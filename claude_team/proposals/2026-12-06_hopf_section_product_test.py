#!/usr/bin/env python3
"""Explorer feasibility test, 2026-12-06 (lane explorer, P1 Hopf route).  EXACT arithmetic only:
integers, Z[sqrt5]/4 for the icosians, and Z[zeta] with zeta = exp(i pi/5) (Phi_10) for the charge sheets.
No floating point enters any assertion.  No fitted or measured input.  No random or synthetic operator.

Native objects rebuilt from the 120 binary icosians (2I), following research_archive/2026-11-12_hopf_charged_carrier/
and research_archive/2026-11-12_q55_hopf_wilson/:
  A      600-cell Cayley adjacency (right multiplication by the 12 icosians with Re = phi/2); L_600 = 12 - A.
  z      Hopf fibre generator, Re z = phi/2 (order 10).  Charge-n functions: f(q z^k) = zeta^(-n k) f(q)  (Q55's B_n).
  V_n    charge-n sheet (12-dim); V_n^15 = its L_600 = 15 eigenspace (A = -3).  A5 acts by left multiplication
         (rotation of the Hopf base); the centre -1 = z^5 acts by (-1)^n.
  faces  20 cosets q<w>, w of order 6; face graph = dodecahedral graph; P3, P5 = face-Laplacian eigenvalue-3/5
         projectors (the hidden 4_3 + 4_5 = H8); F'(y)(q) = y(face(q)) is the (unnormalised) Q55 lift F.

Tests
  T1  E15 = q(A)/q(-3) is the exact spectral projector of A at -3 (rank 16); E12 likewise at A = 0 (rank 25).
  T2  For n in {+2,-2,+4,-4}: the character of the left A5 action on V_n^15 equals chi_4 on all 120 elements
      (so dim V_n^15 = 4, the centre acts trivially, and V_n^15 is the A5 irrep 4).  Full V_n = 3+4+5 (n = +-2),
      3'+4+5 (n = +-4).
  T3  P3 and P5 each carry chi_4 on the face space; the Q55 hidden images P_n F' P_h lie in V_n^15 and are non-zero
      on both 4_3 and 4_5.  Hence Hom_A5(H8, V_n^15) = 2 and Hom_A5(Sym^2 H8, V_n^15) = 3 (exact character sums).
  T4  Section product mu(f, f') = f f' (pointwise on 2I) maps V_2 x V_2 -> V_4 and commutes with every local fibre
      phase (gauge transformation on the 12 base vertices).  On hidden images u = P_2 F' y: mu(u, u) is purely
      charge 4, has a non-zero L = 15 part and a non-zero L = 12 part, and nothing else.
  T5  Compare map1(y) = E15[(P_2 F' y)^2] (section product after the charge-2 lift) with the Q162D-type face product
      map2(y) = P_4 F' P_h (y*y) (pointwise square on the faces, then the charge-4 lift), block by block on
      Sym^2(4_3 + 4_5): exact cross-multiplication tests in Z[zeta].  Outcome: block ratios 1/sqrt5, 2 - sqrt5, 1/3
      (unnormalised lift), so the two native quadratic maps are different lines of the 3-dim Hom space.
  T6  The 2I fibre is Z_10: (charge 4)^2 lands in sheet -2 and (charge 2)(charge 4) in sheet -4 (umklapp).
Executed in the sandbox only (not registered with team CI: a proposal is not a result).
Prints what it established; exits non-zero on any failure.  Run: python 2026-12-06_hopf_section_product_test.py
"""
import itertools
import sys
from fractions import Fraction

import numpy as np

FAIL = []


def check(cond, msg):
    print(("  ok    " if cond else "  FAIL  ") + msg)
    if not cond:
        FAIL.append(msg)


# ----------------------------------------------------------------------------------------------- icosians, exact
# a coordinate is a pair (a, b) meaning (a + b sqrt5)/4
Z0 = (0, 0)


def m2(x, y):
    return (x[0] * y[0] + 5 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def add2(*xs):
    return (sum(x[0] for x in xs), sum(x[1] for x in xs))


def neg2(x):
    return (-x[0], -x[1])


def qmul_raw(p, q):
    a, u1, u2, u3 = p
    b, v1, v2, v3 = q
    return (add2(m2(a, b), neg2(m2(u1, v1)), neg2(m2(u2, v2)), neg2(m2(u3, v3))),
            add2(m2(a, v1), m2(b, u1), m2(u2, v3), neg2(m2(u3, v2))),
            add2(m2(a, v2), m2(b, u2), m2(u3, v1), neg2(m2(u1, v3))),
            add2(m2(a, v3), m2(b, u3), m2(u1, v2), neg2(m2(u2, v1))))


def qmul4(p, q):
    r = qmul_raw(p, q)
    assert all(c[0] % 4 == 0 and c[1] % 4 == 0 for c in r)
    return tuple((c[0] // 4, c[1] // 4) for c in r)


def qconj(p):
    return (p[0], neg2(p[1]), neg2(p[2]), neg2(p[3]))


els = []
for i in range(4):
    for s in (1, -1):
        v = [Z0] * 4
        v[i] = (4 * s, 0)
        els.append(tuple(v))
for sg in itertools.product((1, -1), repeat=4):
    els.append(tuple((2 * s, 0) for s in sg))
BASE = [(0, 0), (2, 0), (1, 1), (-1, 1)]          # 0, 1/2, phi/2, 1/(2 phi)   (scale 4)
for p in itertools.permutations(range(4)):
    if sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2:
        continue
    for sg in itertools.product((1, -1), repeat=3):
        it = iter(sg)
        v = []
        for pos in range(4):
            val = BASE[p[pos]]
            if val == (0, 0):
                v.append((0, 0))
            else:
                t = next(it)
                v.append((t * val[0], t * val[1]))
        els.append(tuple(v))
N = len(els)
idx = {e: i for i, e in enumerate(els)}
print("T0  the binary icosahedral group 2I, exact")
check(N == 120 and len(idx) == 120, "120 distinct icosians")
check(all(add2(*[m2(c, c) for c in e]) == (16, 0) for e in els), "all unit norm (exact in Z[sqrt5])")
mult = np.array([[idx[qmul4(a, b)] for b in els] for a in els], dtype=np.int64)   # KeyError = not closed
E_ID = idx[((4, 0), Z0, Z0, Z0)]
MINUS1 = idx[((-4, 0), Z0, Z0, Z0)]
inv = np.array([idx[qconj(e)] for e in els])
check(all(mult[i, inv[i]] == E_ID for i in range(N)), "closed under multiplication; conj = inverse")


def cls(i):
    r = els[i][0]
    return {(4, 0): "e", (-4, 0): "e", (0, 0): "C2", (2, 0): "C3", (-2, 0): "C3",
            (1, 1): "C5a", (-1, -1): "C5a", (-1, 1): "C5b", (1, -1): "C5b"}[r]


CL = [cls(i) for i in range(N)]
check({c: CL.count(c) for c in set(CL)} == {"e": 2, "C2": 30, "C3": 40, "C5a": 24, "C5b": 24},
      "A5 classes by |Re q| (e, C2, C3, C5a: angle 2pi/5, C5b: angle 4pi/5): sizes 2,30,40,24,24 in 2I")


def power(i, k):
    r = E_ID
    for _ in range(k):
        r = mult[r, i]
    return int(r)


z = next(i for i in range(N) if els[i][0] == (1, 1))       # Re z = phi/2
w = next(i for i in range(N) if els[i][0] == (2, 0))       # Re w = 1/2
zi = [power(z, k) for k in range(10)]
wi = [power(w, k) for k in range(6)]
check(len(set(zi)) == 10 and power(z, 10) == E_ID and zi[5] == MINUS1, "z has order 10 and z^5 = -1")
check(len(set(wi)) == 6 and power(w, 6) == E_ID and wi[3] == MINUS1, "w has order 6 and w^3 = -1")

# ------------------------------------------------------------------------------------------------- Z[zeta], exact
ZP = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (-1, 1, -1, 1),
      (-1, 0, 0, 0), (0, -1, 0, 0), (0, 0, -1, 0), (0, 0, 0, -1), (1, -1, 1, -1)]   # zeta^m, m = 0..9


def zmul(x, y):
    """Product in Z[zeta] (Phi_10 = x^4 - x^3 + x^2 - x + 1) of arrays (..., 4); broadcasting allowed."""
    c = [0] * 7
    for i in range(4):
        for j in range(4):
            c[i + j] = c[i + j] + x[..., i] * y[..., j]
    return np.stack([c[0] - c[4] - c[5], c[1] + c[4] - c[6], c[2] - c[4], c[3] + c[4]], axis=-1)


def zc(t):
    return np.array(t, dtype=object)


check(all(tuple(zmul(zc(ZP[a]), zc(ZP[b]))) == ZP[(a + b) % 10] for a in range(10) for b in range(10)),
      "Z[zeta] table: zeta^a zeta^b = zeta^(a+b mod 10)")
PHI = zc((1, 0, 1, -1))            # phi = zeta + zeta^-1 = 1 + zeta^2 - zeta^3
check(tuple(zmul(PHI, PHI)) == tuple(PHI + zc((1, 0, 0, 0))), "phi^2 = phi + 1 in Z[zeta]")


def embed(v):
    """integer vector (len 120) -> Z[zeta]-valued (120, 4)"""
    out = np.zeros((len(v), 4), dtype=object)
    out[:, 0] = [int(t) for t in v]
    return out


def P10(n, v):
    """10 * (charge-n projector) applied to v (120, 4):  sum_k zeta^(n k) v(q z^k)."""
    out = np.zeros_like(v)
    for k in range(10):
        out = out + zmul(zc(ZP[(n * k) % 10]), v[mult[:, zi[k]]])
    return out


def iszero(v):
    return all(int(t) == 0 for t in np.asarray(v).ravel())


def matvec(M, v):
    """integer matrix (object) times Z[zeta] vector, coefficientwise"""
    return np.stack([M.dot(v[:, c]) for c in range(4)], axis=-1)


# A5 characters as Z[zeta] constants on the classes
CHI = {"1": {"e": 1, "C2": 1, "C3": 1, "C5a": 1, "C5b": 1},
       "3": {"e": 3, "C2": -1, "C3": 0, "C5a": "phi", "C5b": "1-phi"},
       "3'": {"e": 3, "C2": -1, "C3": 0, "C5a": "1-phi", "C5b": "phi"},
       "4": {"e": 4, "C2": 0, "C3": 1, "C5a": -1, "C5b": -1},
       "5": {"e": 5, "C2": 1, "C3": -1, "C5a": 0, "C5b": 0}}


def chiz(name, c):
    val = CHI[name][c]
    if val == "phi":
        return PHI
    if val == "1-phi":
        return zc((1, 0, 0, 0)) - PHI
    return zc((val, 0, 0, 0))


SIZES = {"e": 1, "C2": 15, "C3": 20, "C5a": 12, "C5b": 12}
REP = {c: next(i for i in range(N) if CL[i] == c and els[i][0][0] >= 0) for c in SIZES}
ok = True
for a in CHI:
    for b in CHI:
        s = zc((0, 0, 0, 0))
        for c, sz in SIZES.items():
            s = s + sz * zmul(chiz(a, c), chiz(b, c))
        ok &= tuple(s) == ((60 if a == b else 0), 0, 0, 0)
check(ok, "A5 character table orthonormal (exact, class sizes 1,15,20,12,12)")
CHI4 = {c: CHI["4"][c] for c in SIZES}

# ------------------------------------------------------------------------------------- T1 spectral projectors of A
print("T1  600-cell adjacency and exact spectral projectors")
Cphi = [i for i in range(N) if els[i][0] == (1, 1)]
A = np.zeros((N, N), dtype=np.int64)
for c in Cphi:
    A[np.arange(N), mult[:, c]] += 1
check(len(Cphi) == 12 and z in Cphi, "C_phi: the 12 icosians with Re = phi/2 (contains z)")
check((A == A.T).all() and (A.sum(1) == 12).all(), "A symmetric, 12-regular")
I120 = np.eye(N, dtype=np.int64)
FACT = {"x-12": A - 12 * I120, "x2-6x-36": A @ A - 6 * A - 36 * I120, "x2-4x-16": A @ A - 4 * A - 16 * I120,
        "x+3": A + 3 * I120, "x-3": A - 3 * I120, "x": A.copy(), "x+2": A + 2 * I120}
FVAL = {"x-12": lambda t: t - 12, "x2-6x-36": lambda t: t * t - 6 * t - 36, "x2-4x-16": lambda t: t * t - 4 * t - 16,
        "x+3": lambda t: t + 3, "x-3": lambda t: t - 3, "x": lambda t: t, "x+2": lambda t: t + 2}


def prod_except(skip):
    M = I120.copy()
    for k, F in FACT.items():
        if k == skip:
            continue
        assert np.abs(M).max() < 2 ** 40
        M = M @ F
    return M


full = prod_except(None)
check(not full.any(), "minimal-polynomial identity m(A) = 0, m = (x-12)(x^2-6x-36)(x^2-4x-16)(x+3)(x-3)x(x+2)")
E15p = prod_except("x+3")
c15 = int(np.prod([f(-3) for k, f in FVAL.items() if k != "x+3"]))
E12p = prod_except("x")
c12 = int(np.prod([f(0) for k, f in FVAL.items() if k != "x"]))
check(not ((A + 3 * I120) @ E15p).any() and (E15p @ E15p == c15 * E15p).all() and np.trace(E15p) == 16 * c15,
      f"E15 = q(A)/q(-3), q(-3) = {c15}: idempotent, A E15 = -3 E15, rank = trace = 16 (L_600 = 15 eigenspace)")
check(not (A @ E12p).any() and (E12p @ E12p == c12 * E12p).all() and np.trace(E12p) == 25 * c12,
      f"E12 = q'(A)/q'(0), q'(0) = {c12}: idempotent, A E12 = 0, rank 25 (L_600 = 12 eigenspace)")
E15o = E15p.astype(object)
E12o = E12p.astype(object)

# ----------------------------------------------------------------------------- T2 A5 type of the 15-targets V_n^15
print("T2  A5 character of the left (base-rotation) action on the Q55 charge sheets, exact")
ar = np.arange(N)
for n in (2, -2, 4, -4):
    good15 = True
    full_char = {}
    for g in range(N):
        rows = mult[inv[g], :]                                   # g^-1 q
        val = zc((0, 0, 0, 0))
        nfix = zc((0, 0, 0, 0))
        for k in range(10):
            rk = mult[rows, zi[k]]                               # g^-1 q z^k
            Tk = int(E15p[rk, ar].sum())                         # tr(lambda(g) rho(z^k) E15') ; E15' = c15 E15
            Nk = int((rk == ar).sum())                           # tr(lambda(g) rho(z^k))
            val = val + Tk * zc(ZP[(n * k) % 10])
            nfix = nfix + Nk * zc(ZP[(n * k) % 10])
        good15 &= tuple(val) == (10 * c15 * CHI4[CL[g]], 0, 0, 0)
        full_char[g] = nfix                                      # = 10 chi_{V_n}(g)
    check(good15, f"n = {n:+d}: chi(V_n^15)(g) = chi_4(g) for all 120 g  (dim 4, centre trivial, irrep 4)")
    mults = {}
    for rho in CHI:
        s = zc((0, 0, 0, 0))
        for g in range(N):
            s = s + zmul(chiz(rho, CL[g]), full_char[g])
        assert tuple(s)[1:] == (0, 0, 0) and s[0] % 1200 == 0, (n, rho, s)
        mults[rho] = int(s[0]) // 1200
    want = {"1": 0, "3": 1, "3'": 0, "4": 1, "5": 1} if abs(n) == 2 else {"1": 0, "3": 0, "3'": 1, "4": 1, "5": 1}
    check(mults == want, f"n = {n:+d}: V_n = " + " + ".join(r for r in CHI if mults[r]) + " (12-dim, exact)")

# ------------------------------------------------------------------------------------------- T3 faces and H8
print("T3  Hopf face space, hidden 4_3 + 4_5, and the Q55 hidden images")
cos_w = {}
face = np.zeros(N, dtype=np.int64)
frep = []
for q in range(N):
    key = frozenset(int(mult[q, t]) for t in wi)
    if key not in cos_w:
        cos_w[key] = len(frep)
        frep.append(q)
    face[q] = cos_w[key]
NF = len(frep)
check(NF == 20, "20 faces = cosets q<w>")
f0 = (Z0,) + tuple(els[w][1:])
cent = [qmul_raw(qmul_raw(els[frep[i]], f0), qconj(els[frep[i]]))[1:] for i in range(NF)]
dots = [[add2(*[m2(cent[i][k], cent[j][k]) for k in range(3)]) for j in range(NF)] for i in range(NF)]
adjF = np.zeros((NF, NF), dtype=np.int64)
for i in range(NF):
    others = [dots[i][j] for j in range(NF) if j != i]
    best = max(others, key=lambda t: t[0] + t[1] * 5 ** 0.5)          # float only to rank; equality below is exact
    for j in range(NF):
        if j != i and dots[i][j] == best:
            adjF[i, j] = 1
check((adjF == adjF.T).all() and (adjF.sum(1) == 3).all() and adjF.sum() == 60,
      "face graph: nearest face centres (exact Z[sqrt5] dot products), 3-regular, 30 edges")
I20 = np.eye(NF, dtype=np.int64)
FF = {"x-3": adjF - 3 * I20, "x2-5": adjF @ adjF - 5 * I20, "x-1": adjF - I20, "x": adjF.copy(), "x+2": adjF + 2 * I20}
FFV = {"x-3": lambda t: t - 3, "x2-5": lambda t: t * t - 5, "x-1": lambda t: t - 1, "x": lambda t: t,
       "x+2": lambda t: t + 2}


def fprod(skip):
    M = I20.copy()
    for k, F in FF.items():
        if k != skip:
            M = M @ F
    return M


check(not fprod(None).any(), "dodecahedral minimal polynomial (x-3)(x^2-5)(x-1)x(x+2) annihilates the face graph")
P3p, c3 = fprod("x"), int(np.prod([f(0) for k, f in FFV.items() if k != "x"]))
P5p, c5 = fprod("x+2"), int(np.prod([f(-2) for k, f in FFV.items() if k != "x+2"]))
check((P3p @ P3p == c3 * P3p).all() and np.trace(P3p) == 4 * c3 and not (adjF @ P3p).any(),
      f"P3 = q3(adj)/{c3}: face-Laplacian eigenvalue 3, rank 4")
check((P5p @ P5p == c5 * P5p).all() and np.trace(P5p) == 4 * c5 and not ((adjF + 2 * I20) @ P5p).any(),
      f"P5 = q5(adj)/{c5}: face-Laplacian eigenvalue 5, rank 4")
ok3 = ok5 = True
for g in range(N):
    gi = [int(face[mult[inv[g], frep[i]]]) for i in range(NF)]            # g^-1 . face i
    ok3 &= int(sum(P3p[gi[i], i] for i in range(NF))) == c3 * CHI4[CL[g]]
    ok5 &= int(sum(P5p[gi[i], i] for i in range(NF))) == c5 * CHI4[CL[g]]
check(ok3 and ok5, "chi(4_3) = chi(4_5) = chi_4 under the left action on faces: H8 = 4 + 4 (exact)")
Fp = np.zeros((N, NF), dtype=np.int64)
Fp[np.arange(N), face] = 1
Ao = A.astype(object)


def in15(v):
    return iszero(matvec(Ao, v) + 3 * v)


ok_img = True
nz3 = {n: False for n in (2, -2, 4, -4)}
nz5 = dict(nz3)
for n in (2, -2, 4, -4):
    for j in range(NF):
        for Pp, nz in ((P3p, nz3), (P5p, nz5)):
            v = P10(n, embed(Fp @ Pp[:, j]))
            ok_img &= in15(v)
            nz[n] |= not iszero(v)
check(ok_img, "Q55: every hidden image P_n F' P_h y lies in V_n^15 (exact, all 40 columns x 4 charges)")
check(all(nz3.values()) and all(nz5.values()), "T_n is non-zero on 4_3 and on 4_5 for every n (so injective on each)")
# exact Hom counts from the certified characters
chiH = [2 * CHI4[CL[g]] for g in range(N)]
chiSym = [Fraction(chiH[g] ** 2 + chiH[int(mult[g, g])], 2) for g in range(N)]
m_H = Fraction(sum(chiH[g] * CHI4[CL[g]] for g in range(N)), 120)
m_S = sum(chiSym[g] * CHI4[CL[g]] for g in range(N)) / 120
c4 = [CHI4[CL[g]] for g in range(N)]
m_S4 = sum(Fraction(c4[g] ** 2 + c4[int(mult[g, g])], 2) * c4[g] for g in range(N)) / 120
check(m_H == 2 and m_S == 3 and m_S4 == 1,
      f"Hom_A5(H8, V_n^15) = {m_H}, Hom_A5(Sym^2 H8, V_n^15) = {m_S}, Hom_A5(Sym^2 V_2^15, V_4^15) = {m_S4}")

# ------------------------------------------------------------------------------------------- T4 section product
print("T4  Hopf section product L_2 x L_2 -> L_4 on the hidden images")
vert = np.zeros(N, dtype=np.int64)
cos_z = {}
for q in range(N):
    key = frozenset(int(mult[q, t]) for t in zi)
    cos_z.setdefault(key, len(cos_z))
    vert[q] = cos_z[key]
check(len(cos_z) == 12, "12 Hopf base vertices = cosets q<z>")
theta = [(3 * v + 1) % 10 for v in range(12)]                     # a deterministic non-constant local phase field


def gauge(n, f):
    return zmul(np.stack([zc(ZP[(n * theta[vert[q]]) % 10]) for q in range(N)]), f)


y0 = P3p[:, 0] + P5p[:, 1]
u0 = P10(2, embed(Fp @ y0))
v0 = P10(2, embed(Fp @ (P3p[:, 2] - P5p[:, 3])))
check(iszero(zmul(gauge(2, u0), gauge(2, v0)) - gauge(4, zmul(u0, v0))),
      "local covariance: mu(D_2 f, D_2 f') = D_4 mu(f, f') for a non-constant fibre phase on the 12 vertices")
check(iszero(P10(2, gauge(2, u0)) - 10 * gauge(2, u0)), "local fibre phases preserve the charge sheets")
ok_split = nz15 = nz12 = True
any15 = any12 = False
for (ya, yb) in ((y0, y0), (P3p[:, 0], P3p[:, 0]), (P5p[:, 0], P5p[:, 0]), (P3p[:, 1], P5p[:, 4])):
    ua = P10(2, embed(Fp @ ya))
    ub = P10(2, embed(Fp @ yb))
    mu = zmul(ua, ub)
    ok_split &= iszero(P10(4, mu) - 10 * mu)                       # purely charge 4
    e15 = matvec(E15o, mu)
    e12 = matvec(E12o, mu)
    ok_split &= iszero(c12 * e15 + c15 * e12 - c12 * c15 * mu)       # mu = E15 mu + E12 mu, nothing else
    any15 |= not iszero(e15)
    any12 |= not iszero(e12)
check(ok_split, "mu(u, u') of two charge-2 hidden images is purely charge 4 and lies in (L=15) + (L=12): no 3' part")
check(any15, "the L = 15 projection of the section product is non-zero: map1(y) = E15[(P_2 F' y)^2] != 0")
check(any12, "the section product also has a non-zero L = 12 (A5 type 5) part: it does not stay in the 15 sector")

# --------------------------------------------------------------------- T5 section product vs face product (Q162D)
print("T5  map1 (lift, then section product) vs map2 (face product, then lift), block by block")


def rank_frac(cols):
    M = [[Fraction(int(c[i])) for c in cols] for i in range(len(cols[0]))]
    r = 0
    ncol = len(cols)
    for cidx in range(ncol):
        piv = next((i for i in range(r, len(M)) if M[i][cidx] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][cidx] != 0:
                f = M[i][cidx] / M[r][cidx]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r


def pick(Pp):
    J = []
    for j in range(NF):
        if rank_frac([Pp[:, t] for t in J + [j]]) == len(J) + 1:
            J.append(j)
        if len(J) == 4:
            return J
    raise AssertionError


J3, J5 = pick(P3p), pick(P5p)
basis = [("3", P3p[:, j]) for j in J3] + [("5", P5p[:, j]) for j in J5]
check(rank_frac([b for _, b in basis]) == 8, "8 integer basis vectors of H8 (4 in 4_3, 4 in 4_5)")
U = [P10(2, embed(Fp @ b)) for _, b in basis]
HP = P5p - P3p                                                     # = 30 P_h
B1, B2, blk = {}, {}, {}
for a in range(8):
    for b in range(a, 8):
        B1[a, b] = matvec(E15o, zmul(U[a], U[b]))                  # c15 * 100 * map1-bilinear
        B2[a, b] = P10(4, embed(Fp @ (HP @ (basis[a][1] * basis[b][1]))))   # 300 * map2-bilinear
        blk[a, b] = "".join(sorted(basis[a][0] + basis[b][0]))
check(all(in15(B2[k]) for k in B2), "map2 lands in V_4^15 (Q55 hidden images)")
ratio = {}
for bname in ("33", "55", "35"):
    keys = [k for k in B1 if blk[k] == bname]
    ref = next((k, i) for k in keys for i in range(N) if not iszero(B2[k][i]))
    (k0, i0) = ref
    r1, r2 = B1[k0][i0], B2[k0][i0]
    prop = all(iszero(zmul(B1[k][i], r2) - zmul(B2[k][i], r1)) for k in keys for i in range(N))
    nzb1 = any(not iszero(B1[k]) for k in keys)
    check(prop and nzb1, f"block {bname}: map1 = r_{bname} * map2 on Sym^2 block {bname}, r_{bname} != 0 (exact cross test)")
    ratio[bname] = (r1, r2)
zeta = np.exp(1j * np.pi / 5)


def cval(t):
    return complex(sum(int(t[i]) * zeta ** i for i in range(4)))


rnum = {b: cval(r[0]) / cval(r[1]) * 300 / (100 * c15) for b, r in ratio.items()}   # undo the uniform scalings
for b, r in rnum.items():
    print(f"        r_{b} = {r.real:+.12f} {r.imag:+.12f}i   |r| = {abs(r):.12f}   (display only)")
SQ5 = zc((1, 0, 2, -2))                                            # sqrt5 = 2 phi - 1
check(tuple(zmul(SQ5, SQ5)) == (5, 0, 0, 0), "sqrt5 = 2 phi - 1 in Z[zeta]")
# exact values r = s / t (s in Z[sqrt5], t integer), for the unnormalised lift F' = sqrt6 F; verified by t*300*B1 = s*100*c15*B2
EXACT = {"33": (SQ5, 5, "1/sqrt5"), "55": (zc((2, 0, 0, 0)) - SQ5, 1, "2 - sqrt5"), "35": (zc((1, 0, 0, 0)), 3, "1/3")}
for bname, (s, t, label) in EXACT.items():
    r1, r2 = ratio[bname]
    check(iszero(t * 300 * r1 - 100 * c15 * zmul(s, r2)), f"r_{bname} = {label} exactly (F' normalisation)")
same = all(iszero(zmul(ratio[a][0], ratio[b][1]) - zmul(ratio[b][0], ratio[a][1]))
           for a, b in (("33", "55"), ("33", "35")))
check(not same, "exact outcome: r_33, r_55, r_35 are not all equal, so map1 is NOT proportional to map2 "
                "(the section product and the Q162D face product are different lines of the 3-dim Hom space)")

# ------------------------------------------------------------------- T6 the fibre is Z_10: charges add only mod 10
print("T6  umklapp: the 2I Hopf fibre is Z_10, so section-product charges add mod 10")
u4 = P10(4, embed(Fp @ y0))
u2 = P10(2, embed(Fp @ y0))
m44 = zmul(u4, u4)
m24 = zmul(u2, u4)
check(iszero(P10(-2, m44) - 10 * m44) and not iszero(matvec(E15o, m44)),
      "(charge 4) x (charge 4) lands in sheet -2 (8 = -2 mod 10) with a non-zero L = 15 part")
check(iszero(P10(-4, m24) - 10 * m24) and not iszero(matvec(E15o, m24)),
      "(charge 2) x (charge 4) lands in sheet -4 (6 = -4 mod 10) with a non-zero L = 15 part")
print("        so the section product matches the clock U(1) charge only while |total charge| <= 4,")
print("        i.e. exactly on the four Q55 sheets reached from charge 2 at degree <= 2.")
print()
if FAIL:
    print(f"FEASIBILITY TEST FAILED: {len(FAIL)} check(s)")
    sys.exit(1)
print("FEASIBILITY TEST PASSED (sandbox): V_n^15 = A5 irrep 4 for n = +-2, +-4; Hom_A5(Sym^2 H8, V_4^15) = 3; the Hopf")
print("section product gives a non-zero, locally covariant point map1 of that space, distinct from the face product.")
