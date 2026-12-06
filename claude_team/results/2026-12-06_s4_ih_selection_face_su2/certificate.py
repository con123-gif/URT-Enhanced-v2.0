#!/usr/bin/env python3
"""Certificate for s4.ih_selection_face_su2 (P4.3 / P4 (c)): the I_h test on the face-space u(1)+su(2)+su(3).

Native data, rebuilt exactly with cathedral_engine (same constructions as s4.a5_stable_su3_census):
  * the 20 faces, their centroids c_f, the 60 proper rotations and the antipodal inversion -I (geometry.ih_symmetries);
  * W (Q101 face Hodge, sign rule), Ph (hidden projector), the vertex pentagons O1_k and pentagrams O2_k;
  * g_3, g_3' (the transported adjoint su(3) on sigma + 5) and f1, f2, f3 spanning Hom_A5(3, z), z = z(R W + g_3').

Part I    the inversion P on faces: fixed-point-free involution, central in I_h = A5 x <P>, c_{Pf} = -c_f,
          P W P = -W, P Ph P = Ph, P O1_k P = -O1_{k'}, P O2_k P = -O2_{k'} (k' antipode of k).
Part II   P g_sigma P = g_sigma; P fixes exactly the 3 rotation generators and negates the 5 others: the fixed
          algebra is so(3) (rank 1), so P acts on g_sigma by an outer involution (Cartan class AI).
Part III  P f1 P = f1, P f2 P = -f2, P f3 P = f3; sqrt(kappa) = 10(3 + sqrt5); all 7 su(2)'s built explicitly,
          each a Lie hom image; exactly 3 are I_h-stable (b = 0); P swaps the other 4 in 2 pairs.
Part IV   Hom_A5(3', z) = <f4>, f4 = conj(f3) = J-linear part of Ph (sum_k (x.conj v_k) O1_k) Ph; one more su(2)
          (typing 1; 3'; 3'+5), I_h-stable. Mirror (Galois) for g_3. Totals: 16 A5-stable, 8 I_h-stable.
Part V    native-family projection test: the pentagon and pentagram families N(x) = sum_k (x.v_k) O_k projected
          orthogonally onto z land in <f1, f3>; their directions [alpha : gamma] are compared with the three
          subalgebra directions [1:0], [0:1], [mu:1].
Part VI   Lie{O1_k} = Lie{O2_k} = so(1^perp) (dim 171: mod-p lower bound = structural upper bound); an su(2) of the 7
          lies in it iff it is I_h-stable, so native containment and I_h-stability cut out the same 3 (8 of all 16).
Part VII  vector-operator covariance [f(e_i), N(e_j)] = N(e_i x e_j): the full native families are vector operators for
          none of the 7 su(2)'s; their z-projections for exactly one, the diagonal f1 + f3/mu.

Exactness: Q(sqrt5) matrices are pairs (A, B) of python-flint fmpq_mat meaning A + B sqrt5; ranks over Q(sqrt5) are
half the Q-rank of the realification. Nothing is floating point.
"""
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))
from cathedral_engine import geometry as G  # noqa: E402
from cathedral_engine.fields import Q5  # noqa: E402
from flint import fmpq, fmpq_mat  # noqa: E402

CHECKS = []
T0 = time.time()


def ok(cond, msg):
    if not cond:
        raise SystemExit("FAIL: " + msg)
    CHECKS.append(msg)


def q(x):
    x = Fr(x)
    return fmpq(x.numerator, x.denominator)


class KM:
    """matrix A + B sqrt5 over Q(sqrt5), A and B fmpq_mat."""
    __slots__ = ("A", "B")

    def __init__(self, A, B):
        self.A, self.B = A, B

    @staticmethod
    def of(rows):
        rows = [[Q5.coerce(x) for x in r] for r in rows]
        n, m = len(rows), len(rows[0])
        return KM(fmpq_mat(n, m, [q(x.a) for r in rows for x in r]), fmpq_mat(n, m, [q(x.b) for r in rows for x in r]))

    def __add__(s, o):
        return KM(s.A + o.A, s.B + o.B)

    def __sub__(s, o):
        return KM(s.A - o.A, s.B - o.B)

    def __neg__(s):
        return KM(-s.A, -s.B)

    def __mul__(s, o):
        if isinstance(o, KM):
            return KM(s.A * o.A + 5 * (s.B * o.B), s.A * o.B + s.B * o.A)
        o = Q5.coerce(o)
        return KM(s.A * q(o.a) + s.B * (5 * q(o.b)), s.A * q(o.b) + s.B * q(o.a))

    def T(s):
        return KM(s.A.transpose(), s.B.transpose())

    def conj(s):
        return KM(s.A, -s.B)

    def zero(s):
        return s.A == fmpq_mat(s.A.nrows(), s.A.ncols()) and s.B == fmpq_mat(s.B.nrows(), s.B.ncols())

    def entry(s, i, j):
        return Q5(Fr(int(s.A[i, j].p), int(s.A[i, j].q)), Fr(int(s.B[i, j].p), int(s.B[i, j].q)))

    def vec(s):
        return [s.entry(i, j) for i in range(s.A.nrows()) for j in range(s.A.ncols())]

    def tr(s):
        return sum((s.entry(i, i) for i in range(s.A.nrows())), Q5(0))


def frob(X, Y):
    """Frobenius inner product tr(X^T Y)."""
    return (X.T() * Y).tr()


def krank(vectors):
    rows = []
    for v in vectors:
        rows.append([x.a for x in v] + [x.b for x in v])
        rows.append([5 * x.b for x in v] + [x.a for x in v])
    M = fmpq_mat(len(rows), len(rows[0]), [q(x) for r in rows for x in r])
    r = M.rank()
    ok(r % 2 == 0, "K0: realified rank is even")
    return r // 2


def kinv(M):
    n = M.A.nrows()
    R = fmpq_mat(2 * n, 2 * n)
    for i in range(n):
        for j in range(n):
            R[i, j] = M.A[i, j]; R[i, j + n] = 5 * M.B[i, j]
            R[i + n, j] = M.B[i, j]; R[i + n, j + n] = M.A[i, j]
    Ri = R.inv()
    A = fmpq_mat(n, n, [Ri[i, j] for i in range(n) for j in range(n)])
    B = fmpq_mat(n, n, [Ri[i + n, j] for i in range(n) for j in range(n)])
    return KM(A, B)


def br(X, Y):
    return X * Y - Y * X


def permute(X, p):
    """P_g X P_g^T with (P_g x)_{p[i]} = x_i."""
    n = len(p)
    inv = [0] * n
    for i, j in enumerate(p):
        inv[j] = i
    return KM(fmpq_mat(n, n, [X.A[inv[i], inv[j]] for i in range(n) for j in range(n)]),
              fmpq_mat(n, n, [X.B[inv[i], inv[j]] for i in range(n) for j in range(n)]))


def permute_rows(M, p):
    n, m = M.A.nrows(), M.A.ncols()
    inv = [0] * n
    for i, j in enumerate(p):
        inv[j] = i
    return KM(fmpq_mat(n, m, [M.A[inv[i], j] for i in range(n) for j in range(m)]),
              fmpq_mat(n, m, [M.B[inv[i], j] for i in range(n) for j in range(m)]))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def span_stable(basis, img):
    """span(img) = span(basis), both lists of KM of the same size and rank."""
    return krank([X.vec() for X in basis]) == krank([X.vec() for X in basis + img]) == krank([X.vec() for X in img])


# ============================================================================ native data
SYMS = G.ih_symmetries()
ROTS = G.a5_rotations()
VPERM = [g for g, _ in ROTS]
FACES = G.icosahedron()["faces"]
_fidx = {frozenset(f): i for i, f in enumerate(FACES)}


def face_perm(g):
    return tuple(_fidx[frozenset(g[v] for v in f)] for f in FACES)


FPERM = [face_perm(g) for g in VPERM]
V = [tuple(Q5.coerce(x) for x in p) for p in G.vertices("icosahedron")]
CENT = [tuple(V[f[0]][i] + V[f[1]][i] + V[f[2]][i] for i in range(3)) for f in FACES]
INV = [(g, R, s) for g, R, s in SYMS
       if all(Q5.coerce(R[i][j]) == Q5(-1 if i == j else 0) for i in range(3) for j in range(3))]
ok(len(INV) == 1 and INV[0][2] < 0, "I0: exactly one of the 120 icosahedral symmetries is -I (improper)")
VINV = INV[0][0]
PINV = face_perm(VINV)
ok(all(tuple(-x for x in V[k]) == V[VINV[k]] for k in range(12)), "I1: -I maps each vertex to its antipode")
ok(all(PINV[PINV[f]] == f and PINV[f] != f for f in range(20)), "I2: the face inversion P is a fixed-point-free involution")
ok(all(tuple(-x for x in CENT[f]) == CENT[PINV[f]] for f in range(20)), "I3: c_{P f} = -c_f for all 20 faces")
ok(all(tuple(p[PINV[f]] for f in range(20)) == tuple(PINV[p[f]] for f in range(20)) for p in FPERM),
   "I4: P commutes with all 60 rotations on faces (I_h = A5 x <P>, P central)")
ID20 = KM.of([[1 if i == j else 0 for j in range(20)] for i in range(20)])


def Pc(X):
    return permute(X, PINV)


Wl = [[0] * 20 for _ in range(20)]
for i in range(20):
    for j in range(20):
        if i != j:
            common = set(FACES[i]) & set(FACES[j])
            if common:
                n = cross(CENT[i], CENT[j])
                tot = sum((dot(V[k], n) for k in common), Q5(0))
                Wl[i][j] = 0 if tot.is_zero() else tot.sign()
W = KM.of(Wl)
Ph = KM.of(G.icosahedron()["Ph"])
ok((W + W.T()).zero() and all(permute(W, p).vec() == W.vec() for p in FPERM), "W1: W antisymmetric and A5-invariant")
ok((W * W + Ph * Q5(15)).zero(), "W2: W^2 = -15 Ph")
ok((Pc(W) + W).zero(), "I5: P W P = -W (W is I_h-odd: inversion acts on the u(1) = R W by -1)")
ok((Pc(Ph) - Ph).zero(), "I6: P Ph P = Ph (the hidden 8 is I_h-stable)")

O1 = [[[0] * 20 for _ in range(20)] for _ in range(12)]
O2 = [[[0] * 20 for _ in range(20)] for _ in range(12)]
for i in range(20):
    for j in range(20):
        common = set(FACES[i]) & set(FACES[j])
        if i != j and common:
            n = cross(CENT[i], CENT[j])
            for k in common:
                y = dot(V[k], n)
                ok(not y.is_zero(), "N0: orientation sign nonzero")
                (O1 if len(common) == 2 else O2)[k][i][j] = y.sign()
O1m = [KM.of(O) for O in O1]
O2m = [KM.of(O) for O in O2]
ok(all(((Pc(O1m[k]) + O1m[VINV[k]]).zero() and (Pc(O2m[k]) + O2m[VINV[k]]).zero()) for k in range(12)),
   "I7: P O1_k P = -O1_{k'} and P O2_k P = -O2_{k'} (k' = antipode of k; inversion reverses orientation)")
Wsum = O2m[0]
for k in range(1, 12):
    Wsum = Wsum + O2m[k]
ok((Wsum - W).zero(), "N1: W = sum_k O2_k (pentagrams)")

# ============================================================================ Part II: g_3, g_3' under P
HATS = [[[Fr(1) if (i, j) == ((a + 2) % 3, (a + 1) % 3) else Fr(-1) if (i, j) == ((a + 1) % 3, (a + 2) % 3) else Fr(0)
          for j in range(3)] for i in range(3)] for a in range(3)]


def m3(f):
    return [[Fr(f(i, j)) for j in range(3)] for i in range(3)]


SYM = [m3(lambda i, j: int((i, j) in ((0, 1), (1, 0)))), m3(lambda i, j: int((i, j) in ((0, 2), (2, 0)))),
       m3(lambda i, j: int((i, j) in ((1, 2), (2, 1)))), m3(lambda i, j: (i == j == 0) - (i == j == 1)),
       m3(lambda i, j: (i == j == 1) - (i == j == 2))]


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def msub(a, b):
    return [[a[i][j] - b[i][j] for j in range(3)] for i in range(3)]


def mcom(a, b):
    return msub(mm(a, b), mm(b, a))


def coords(A, S):
    return [A[2][1], A[0][2], A[1][0], S[0][1], S[0][2], S[1][2], S[0][0], -S[2][2]]


Z3 = [[Fr(0)] * 3 for _ in range(3)]
BASIS8 = [(h, Z3) for h in HATS] + [(Z3, s) for s in SYM]
ok(all(coords(A, S) == [Fr(int(i == k)) for i in range(8)] for k, (A, S) in enumerate(BASIS8)), "M0: model su(3) basis")
AD = []
for (A, S) in BASIS8:
    cols = [coords(msub(mcom(A, A2), mcom(S, S2)), msub(mcom(A, S2), mcom(A2, S))) for (A2, S2) in BASIS8]
    AD.append([[cols[j][i] for j in range(8)] for i in range(8)])

E3 = KM.of([[x for x in p] for p in CENT])
E5 = KM.of([[sum((p[i] * S[i][j] * p[j] for i in range(3) for j in range(3)), Q5(0)) for S in SYM] for p in CENT])
E3p = kinv(E3.T() * E3) * E3.T()
E5p = kinv(E5.T() * E5) * E5.T()
for (_, Rg), p in zip(ROTS, FPERM):
    ok((permute_rows(E3, p) - E3 * KM.of(Rg)).zero(), "G0: P_g iota_3 = iota_3 R_g on faces (typed 3)")


def blk(M, r0, r1, c0, c1):
    return KM.of([[M[i][j] for j in range(c0, c1)] for i in range(r0, r1)])


ROT_G = [E3 * blk(AD[k], 0, 3, 0, 3) * E3p + E5 * blk(AD[k], 3, 8, 3, 8) * E5p for k in range(3)]
PARTS = [(E3 * blk(AD[k], 0, 3, 3, 8) * E5p, E5 * blk(AD[k], 3, 8, 0, 3) * E3p) for k in range(3, 8)]
X0, Y0 = PARTS[0]
t = None
for i in range(20):
    for j in range(20):
        y = Y0.entry(i, j)
        if t is None and not y.is_zero():
            t = -X0.T().entry(i, j) * y.inverse()
ok(t == Q5(Fr(35, 24), Fr(-5, 8)), "G1: t = lambda^2 = 35/24 - 5 sqrt5/8 on faces (as in the census)")
SYM_G = [X + Y * t for X, Y in PARTS]
G3 = ROT_G + SYM_G
G3c = [X.conj() for X in G3]                                     # g_3' (sigma = 3')
for name, gens in (("g_3", G3), ("g_3'", G3c)):
    ok(all((X + X.T()).zero() for X in gens), f"G2[{name}]: generators antisymmetric")
    base = [X.vec() for X in gens]
    ok(krank(base) == 8 and krank(base + [br(gens[i], gens[j]).vec() for i in range(8) for j in range(i + 1, 8)]) == 8,
       f"G3[{name}]: dim 8 and closed")
    ok(span_stable(gens, [Pc(X) for X in gens]), f"II1[{name}]: P {name} P = {name} (the su(3) is I_h-stable)")
    ok(all((Pc(X) - X).zero() for X in gens[:3]) and all((Pc(X) + X).zero() for X in gens[3:]),
       f"II2[{name}]: P fixes the 3 rotation generators and negates the 5 symmetric ones (+1 on sigma, -1 on 5)")
    rot = gens[:3]
    ok(all(br(rot[a], rot[(a + 1) % 3]).vec() == rot[(a + 2) % 3].vec() for a in range(3)),
       f"II3[{name}]: the fixed algebra {name}^P is so(3) ([e_a, e_b] = e_c): rank 1 < 2, so P is an OUTER involution")
    ok(all((X * W).zero() and (W * X).zero() for X in gens), f"II4[{name}]: X W = W X = 0")

# ============================================================================ Part III: the su(2) factor under P
alpha = (E3.T() * E3).entry(0, 0)
one20 = KM.of([[1] for _ in range(20)])


def hat(x):
    return KM.of([[0, -x[2], x[1]], [x[2], 0, -x[0]], [-x[1], x[0], 0]])


def colvec(x):
    return KM.of([[xi] for xi in x])


def jlin(Z):
    return (Z - W * Z * W * Q5(Fr(1, 15))) * Q5(Fr(1, 2))


def family(Om, x, verts):
    out = None
    for k in range(12):
        term = Om[k] * dot(verts[k], x)
        out = term if out is None else out + term
    return out


def f1(x):
    return E3 * hat(x) * E3p


def f2(x):
    u = E3 * colvec(x)
    return u * one20.T() - one20 * u.T()


def f3(x):
    return jlin(Ph * family(O1m, x, V) * Ph)


E = [(Q5(1), Q5(0), Q5(0)), (Q5(0), Q5(1), Q5(0)), (Q5(0), Q5(0), Q5(1))]
F = {"f1": [f1(e) for e in E], "f2": [f2(e) for e in E], "f3": [f3(e) for e in E]}
zgen = G3c + [W]
ok(all((X + X.T()).zero() for L in F.values() for X in L), "S0: f1, f2, f3 take values in so(20)")
ok(all(br(X, Y).zero() for L in F.values() for X in L for Y in zgen), "S1: f1, f2, f3 commute with g_3' and W")
ok(krank([X.vec() for L in F.values() for X in L]) == 9, "S2: f1, f2, f3 independent")


def coeff(X, Y):
    for i in range(20):
        for j in range(20):
            y = Y.entry(i, j)
            if not y.is_zero():
                s = X.entry(i, j) * y.inverse()
                ok((X - Y * s).zero(), "S3: bracket is a multiple of the predicted element")
                return s
    raise SystemExit("FAIL: zero reference")


kap = coeff(br(F["f2"][0], F["f2"][1]), f1(cross(E[0], E[1])))
mu = coeff(br(F["f3"][0], F["f3"][1]), f3(cross(E[0], E[1])))
ok(kap == Q5(1400, 600) and mu == Q5(2, Fr(-2, 3)) and kap == alpha * 20, "S4: kappa = 1400 + 600 sqrt5, mu = 2 - (2/3) sqrt5")
SQK = Q5(30, 10)
ok(SQK * SQK == kap and SQK > 0, "S5: sqrt(kappa) = 10 (3 + sqrt5) lies in Q(sqrt5)")
for nm, sgn in (("f1", 1), ("f2", -1), ("f3", 1)):
    ok(all((Pc(X) - X * sgn).zero() for X in F[nm]),
       f"III1: P {nm}(x) P = {'+' if sgn > 0 else '-'}{nm}(x) for x = e1, e2, e3")

HALF = Q5(Fr(1, 2))
BL = HALF * SQK.inverse()                                        # b = 1/(2 sqrt kappa)
AB = {"0": (Q5(0), Q5(0)), "1": (Q5(1), Q5(0)), "L": (HALF, BL), "R": (HALF, -BL)}
CC = {"0": Q5(0), "m": mu.inverse()}
SU2 = {}
for abk, (a, b) in AB.items():
    for ck, c in CC.items():
        if (abk, ck) == ("0", "0"):
            continue
        fx = [F["f1"][i] * a + F["f2"][i] * b + F["f3"][i] * c for i in range(3)]
        for i in range(3):
            j, k = (i + 1) % 3, (i + 2) % 3
            ok((br(fx[i], fx[j]) - fx[k]).zero(), f"III2[{abk}{ck}]: [f e_i, f e_j] = f(e_i x e_j): a Lie hom, image su(2)")
        ok(krank([X.vec() for X in fx]) == 3, f"III3[{abk}{ck}]: injective (dim 3)")
        SU2[(abk, ck)] = (a, b, c, fx)
ok(len(SU2) == 7, "III4: the 7 su(2)'s of the census, each built explicitly over Q(sqrt5)")
keys = sorted(SU2)
ok(all(krank([X.vec() for X in SU2[u][3] + SU2[v][3]]) > 3 for i, u in enumerate(keys) for v in keys[i + 1:]),
   "III5: the 7 images are pairwise distinct")
STABLE = []
for key in keys:
    a, b, c, fx = SU2[key]
    st = span_stable(fx, [Pc(X) for X in fx])
    ok(st == b.is_zero(), f"III6[{key[0]}{key[1]}]: I_h-stable iff b = 0")
    if st:
        ok(all((Pc(X) - X).zero() for X in fx), f"III7[{key[0]}{key[1]}]: P acts trivially on it (typed 3_g: axial)")
        STABLE.append(key)
    else:
        sw = ({"L": "R", "R": "L"}[key[0]], key[1])
        ok(span_stable(SU2[sw][3], [Pc(X) for X in fx]), f"III8[{key[0]}{key[1]}]: P maps it onto the {sw[0]}{sw[1]} one")
ok(STABLE == [("0", "m"), ("1", "0"), ("1", "m")],
   "III9: exactly 3 of the 7 are I_h-stable: f1, f3/mu and f1 + f3/mu; the 4 others form 2 swapped pairs")

# ============================================================================ Part IV: the 3'-typed su(2) and the mirror
CL = G.a5_character_table()["classes"]
CHI = G.a5_character_table()["table"]
IRR = G.a5_character_table()["irreps"]
CLS = [G.a5_class_of(R) for _, R in ROTS]
sq = {c: G.a5_class_of([[sum(R[i][k] * R[k][j] for k in range(3)) for j in range(3)] for i in range(3)])
      for c, (_, R) in zip(CLS, ROTS)}
chi13 = {c: 1 + CHI[c]["3"] for c in CL}
chi_z = {c: (chi13[c] * chi13[c] - chi13[sq[c]]) * Q5(Fr(1, 2)) + CHI[c]["4"] * CHI[c]["4"] for c in CL}
dz = G.decompose_character(chi_z)
ok(tuple(dz.get(x, 0) for x in IRR) == (1, 3, 1, 1, 1), "IV1: z = 1+3*3+3'+4+5: Hom_A5(3, z) = 3, Hom_A5(3', z) = 1")
VC = [tuple(x.conj() for x in v) for v in V]


def f4(x):
    return jlin(Ph * family(O1m, x, VC) * Ph)


F4 = [f4(e) for e in E]
ok(all((X - Y.conj()).zero() for X, Y in zip(F4, F["f3"])), "IV2: f4(e_i) = conj(f3(e_i)) (O1_k, Ph, W rational)")
ok(all((X + X.T()).zero() for X in F4) and all(br(X, Y).zero() for X in F4 for Y in zgen),
   "IV3: f4 takes values in z (commutes with g_3' and W)")
for (_, Rg), p in zip(ROTS, FPERM):
    Rc = [[Q5.coerce(Rg[r][c]).conj() for c in range(3)] for r in range(3)]
    for e in E:
        Re = tuple(sum((Rc[r][c] * e[c] for c in range(3)), Q5(0)) for r in range(3))
        ok((f4(Re) - permute(f4(e), p)).zero(), "IV4: f4(conj(R_g) x) = P_g f4(x) P_g^T for all 60 g (typed 3')")
nu = coeff(br(F4[0], F4[1]), f4(cross(E[0], E[1])))
ok(nu == mu.conj() and not nu.is_zero(), "IV5: [f4 x, f4 y] = nu f4(x cross y), nu = conj(mu) = 2 + (2/3) sqrt5 != 0")
for i in range(3):
    for j in range(3):
        ok((br(F4[i], F4[j]) - f4(cross(E[i], E[j])) * nu).zero(), "IV5b: [f4 e_i, f4 e_j] = nu f4(e_i x e_j) for all i, j")
ok(all(br(X, Y).zero() for X in F4 for L in F.values() for Y in L), "IV6: f4 commutes with f1, f2, f3")
ok(all((Pc(X) - X).zero() for X in F4), "IV7: P f4 P = f4: the 3'-typed su(2) f4/nu is I_h-stable (typed 3'_g)")
ok(all((X * W - W * X).zero() for X in G3) and all(br(X, Y).zero() for X in F4 for Y in G3),
   "IV8: f4 also commutes with g_3 (hidden-8 support), so the mirror z(R W + g_3) contains conj(f1), conj(f2), f3, f4")
# mirror: Galois conjugation (P, W, Ph, O_k rational) maps every identity above to the g_3 side; executed spot checks
for nm, sgn in (("f1", 1), ("f2", -1), ("f3", 1)):
    ok(all((Pc(X.conj()) - X.conj() * sgn).zero() for X in F[nm]), f"IV9: mirror: P conj({nm}) P = {'+' if sgn > 0 else '-'}conj({nm})")
ok(all(br(X.conj(), Y).zero() for L in F.values() for X in L for Y in G3), "IV10: mirror: conj(f1, f2, f3) commute with g_3")

# ============================================================================ Part V: native-family projection test
def proj_coeffs(N):
    """coefficients (a, b, c) of the orthogonal projection of N(e_1) onto span{f1(e_1), f2(e_1), f3(e_1)}."""
    basis = [F["f1"][0], F["f2"][0], F["f3"][0]]
    Gm = [[frob(X, Y) for Y in basis] for X in basis]
    rhs = [frob(X, N) for X in basis]
    M = KM.of(Gm)
    sol = kinv(M) * KM.of([[r] for r in rhs])
    return [sol.entry(i, 0) for i in range(3)]


ok(frob(F["f1"][0], F["f3"][0]).is_zero() and frob(F["f2"][0], F["f3"][0]).is_zero() and frob(F["f1"][0], F["f2"][0]).is_zero(),
   "V0: f1, f2, f3 are Frobenius-orthogonal")
NATIVE = {}
for nm, Om in (("pentagons O1", O1m), ("pentagrams O2", O2m)):
    Nx = [family(Om, e, V) for e in E]
    ok(all((Pc(X) - X).zero() for X in Nx), f"V1[{nm}]: the family N(x) = sum_k (x.v_k) O_k is I_h-even")
    for (_, Rg), p in zip(ROTS, FPERM):
        for e, Ne in zip(E, Nx):
            Re = tuple(sum((Q5.coerce(Rg[r][c]) * e[c] for c in range(3)), Q5(0)) for r in range(3))
            ok((family(Om, Re, V) - permute(Ne, p)).zero(),
               f"V1b[{nm}]: N(R_g x) = P_g N(x) P_g^T for all 60 rotations (A5-equivariant, typed 3)")
    a, b, c = proj_coeffs(Nx[0])
    ok(b.is_zero(), f"V2[{nm}]: its z-projection has no f2 component (parity)")
    resid = [Nx[i] - F["f1"][i] * a - F["f3"][i] * c for i in range(3)]
    ok(all(frob(R_, Y).is_zero() for R_ in resid for L in F.values() for Y in L) and all(frob(R_, Y).is_zero() for R_ in resid for Y in F4),
       f"V3[{nm}]: residual orthogonal to every f_i(e_j) and f4(e_j): proj_z N = a f1 + c f3 exactly")
    NATIVE[nm] = (a, c)
aP, cP = NATIVE["pentagons O1"]
aQ, cQ = NATIVE["pentagrams O2"]
ok(cP == 1, "V4: pentagons: the f3 coefficient is 1 (f3 is by definition the J-linear hidden block of this family)")


def classify_dir(a, c):
    if c.is_zero():
        return "[1:0] = f1 (subalgebra)"
    if a.is_zero():
        return "[0:1] = f3 (subalgebra)"
    if a == mu * c:
        return "[mu:1] = f1 + f3/mu (subalgebra)"
    return "not a subalgebra direction"


DIR_P, DIR_Q = classify_dir(aP, cP), classify_dir(aQ, cQ)
ok(DIR_P == "not a subalgebra direction", f"V5: pentagons: [a : c] = [{aP} : {cP}] is none of [1:0], [0:1], [mu:1]")
ok(DIR_Q == "not a subalgebra direction", f"V6: pentagrams: [a : c] = [{aQ} : {cQ}] is none of [1:0], [0:1], [mu:1]")
det = aP * cQ - aQ * cP
ok(not det.is_zero(), "V7: the two native families project onto independent directions: span{proj P, proj Q} = <f1, f3>")
F13 = [X.vec() for X in F["f1"] + F["f3"]]
for nm, (a, c) in NATIVE.items():
    Px = [F["f1"][i] * a + F["f3"][i] * c for i in range(3)]
    gen = [X.vec() for X in Px] + [br(Px[i], Px[j]).vec() for i in range(3) for j in range(i + 1, 3)]
    ok(krank(gen) == 6 and krank(gen + F13) == 6,
       f"V8[{nm}]: the projected family plus its brackets span exactly f1(R^3) + f3(R^3) (dim 6)")
ok(all(br(X, Y).zero() for X in F["f1"] for Y in F["f3"]) and krank(F13) == 6,
   "V9: f1(R^3) + f3(R^3) = su(2) + su(2) (commuting ideals) is a Lie algebra: the Lie closure of either projected native "
   "family is exactly this so(4), which contains all three I_h-stable su(2)'s")

# ============================================================================ Part VI: containment in the native face algebra
import numpy as np  # noqa: E402

PR = 1000003                                                     # prime; mod-p dimensions are lower bounds over Q


def lie_closure_dim_modp(gen_lists, cap):
    """dim over F_p of the Lie algebra generated by integer 20x20 matrices: ad(S)-closure of span(S) (right-normed
    brackets span Lie(S)); a lower bound for the dimension over Q. Stops early at the structural cap."""
    S = [np.array(g, dtype=np.int64) % PR for g in gen_lists]
    rows, queue = [], []

    def add(M):
        v = M.reshape(-1) % PR
        for j, r in rows:
            if v[j]:
                v = (v - v[j] * r) % PR
        if v.any():
            j = int(np.flatnonzero(v)[0])
            v = (v * pow(int(v[j]), PR - 2, PR)) % PR
            rows.append((j, v))
            queue.append(v.reshape(20, 20))

    for g in S:
        add(g)
    while queue and len(rows) < cap:
        Y = queue.pop()
        for s in S:
            add((s @ Y - Y @ s) % PR)
            if len(rows) >= cap:
                break
    return len(rows)


ONE = [[1] for _ in range(20)]
onev = KM.of(ONE)
NATIVE_GENS = {"pentagons O1": O1, "pentagrams O2": O2, "pentagons + pentagrams": O1 + O2}
ok(all((KM.of(g) * onev).zero() and (KM.of(g) + KM.of(g).T()).zero() for g in O1 + O2),
   "VI1: every O1_k, O2_k is antisymmetric and kills the constant vector, so Lie{O1, O2} lies in so(1^perp) (dim 171)")
DIMS = {nm: lie_closure_dim_modp(gl, 171) for nm, gl in NATIVE_GENS.items()}
ok(all(d == 171 for d in DIMS.values()),
   "VI2: Lie{O1_k} = Lie{O2_k} = Lie{O1_k, O2_k} = so(1^perp) exactly (mod-p lower bound 171 = structural upper "
   "bound 171, for the pentagons alone, the pentagrams alone and both)")
inside = {}
for key in keys:
    a, b, c, fx = SU2[key]
    moved = krank([(X * onev).vec() for X in fx])
    inside[key] = (moved == 0)
    ok(moved in (0, 3), f"VI3[{key[0]}{key[1]}]: the su(2) either kills the constants or no nonzero element of it does")
ok(all(inside[k] == (k in STABLE) for k in keys),
   "VI4: an su(2) of the 7 lies in the native face algebra so(1^perp) iff it is I_h-stable (b = 0)")
ok(all((X * onev).zero() for X in G3 + G3c + [W] + F4) and all((X.conj() * onev).zero() for X in F["f1"] + F["f3"]),
   "VI5: W, g_3, g_3', f4 and the mirrors conj(f1), conj(f3) = f4 all kill the constants (inside so(1^perp))")
ok(krank([(X.conj() * onev).vec() for X in F["f2"]]) == 3, "VI6: mirror: conj(f2) moves the constants (outside so(1^perp))")


# ============================================================================ Part VII: vector-operator covariance
def is_vector_operator(fx, N):
    """[f(e_i), N(e_j)] = N(e_i x e_j) for all i, j (N linear, given on the basis)."""
    for i in range(3):
        for j in range(3):
            k = cross(E[i], E[j])
            Nk = N[0] * Q5(0)
            for s in range(3):
                if not k[s].is_zero():
                    Nk = Nk + N[s] * k[s]
            if not (br(fx[i], N[j]) - Nk).zero():
                return False
    return True


VEC = {}
for nm, Om in (("pentagons O1", O1m), ("pentagrams O2", O2m)):
    full = [family(Om, e, V) for e in E]
    a, c = NATIVE[nm]
    projd = [F["f1"][i] * a + F["f3"][i] * c for i in range(3)]
    VEC[nm] = ([k for k in keys if is_vector_operator(SU2[k][3], full)],
               [k for k in keys if is_vector_operator(SU2[k][3], projd)])
    ok(VEC[nm][0] == [], f"VII1[{nm}]: the full native family is a vector operator for NONE of the 7 su(2)'s")
    ok(VEC[nm][1] == [("1", "m")], f"VII2[{nm}]: its z-projection is a vector operator for exactly one of the 7: the "
                                   "diagonal f1 + f3/mu (I_h-stable, inside the native face algebra)")

# ============================================================================ report
print("I_h TEST ON THE FACE-SPACE u(1)+su(2)+su(3) (exact over Q(sqrt5)):")
print("  inversion P: P W P = -W; P g_sigma P = g_sigma acting as the outer involution with fixed algebra so(3)")
print(f"  P f1 P = f1, P f2 P = -f2, P f3 P = f3; kappa = {kap} (sqrt = {SQK}), mu = {mu}")
for key in keys:
    a, b, c, _ = SU2[key]
    print(f"  su(2) (a, b, c) = ({a}, {b}, {c}): {'I_h-STABLE' if key in STABLE else 'swapped by P'}")
print(f"  3'-typed: f4 = conj(f3), nu = {nu}: one more su(2), I_h-stable. Totals: 16 A5-stable, 8 I_h-stable "
      "u(1)+su(2)+su(3) in so(face 20)")
print(f"  native projections onto z: pentagons [a:c] = [{aP} : {cP}] -> {DIR_P}; pentagrams [{aQ} : {cQ}] -> {DIR_Q}")
print("THEOREM (exact): of the 7 registry-typed u(1)+su(2)+su(3) in so(face 20), exactly 3 are I_h-stable "
      "(su(2) = f1, f3/mu, f1 + f3/mu); inversion swaps su(2)_L <-> su(2)_R; it acts on R W by -1 and on g_3' by "
      "its outer involution; Lie{O1_k} = Lie{O2_k} = so(1^perp) and an su(2) of the 7 lies in it iff it is I_h-stable; "
      "neither native pentagon nor pentagram family projects onto any su(2) direction; the z-projected native families are "
      "vector operators for exactly one of the 7 (the diagonal f1 + f3/mu), the full families for none.")
print(f"  native face algebra (mod-p dims, lower bounds; cap 171 = dim so(1^perp)): {DIMS}")
print(f"PASS: {len(CHECKS)} checks in {time.time() - T0:.1f} s (sandbox or CI, exact over Q and Q(sqrt5))")
