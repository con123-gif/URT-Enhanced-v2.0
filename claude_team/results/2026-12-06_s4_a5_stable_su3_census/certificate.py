#!/usr/bin/env python3
"""Certificate for s4.a5_stable_su3_census (P4.3 / P4 (c)): every A5-stable su(3) in so(V) for the native carriers.

Native carriers, rebuilt exactly with cathedral_engine (same 60 proper rotations everywhere):
  * vertex 12: permutation action on the icosahedron vertices (geometry.a5_rotations);
  * face 20:   permutation action on the 20 faces (geometry.icosahedron()["faces"]);
  * hidden 8:  the orthogonal complement of im C in the face space (C = face-vertex incidence, Q79-Q83);
  * codes 64:  the Q3 geometric A5 on the 64 axis codes (histories.a5_on_codes), i.e. H64 in code coordinates;
  * End(4):    the hidden quartet's End(4) = 4 (x) 4 under conjugation (the registry carrier of Q23), by character.

Part A (characters, exact in Q(sqrt5)): A5 characters of the carriers; for every real irrep R of su(3) with
dim_R R <= 64 the A5 character b_R of R o sigma for sigma in {1, 3, 3'} (Jacobi-Trudi Laurent polynomial
s_lambda(z, 1, 1/z) evaluated by Chebyshev recursion at t = chi_sigma - 1, so no angle is typed in); then the
complete enumeration of the data (sigma, {c_R}) with chi_V = sum_R b_R chi_{c_R} (Theorem 1 of RESULT.md), and for
each datum the orbit dimension d = dim so(V)^A5 - dim z(g)^A5.

Part B (explicit, exact): the two A5-stable su(3) on the vertex 12 and on the face 20, built as the transported
adjoint of the model su(3) = so(3) + Sym^2_0(R^3) (A5 acting through the geometric rotations; sigma = 3), and the
Galois conjugate (sigma = 3'). Checked: antisymmetric, dimension 8, closed, [g, g] = g, A5-stable, unique (sign
normal form), supported on sigma + 5.

Part C (face 20): so(20)^A5 = R W (W the Q101 face Hodge operator), [W, g_sigma] = 0, so R W + g_sigma are the
only A5-stable u(1) + su(3) in so(face 20).

Exactness: Q(sqrt5) matrices are pairs (A, B) of python-flint fmpq_mat meaning A + B sqrt5; ranks over Q(sqrt5) are
half the Q-rank of the realification [[A, B], [5B, A]] (row form). Nothing is floating point.
"""
import hashlib
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))
from cathedral_engine import geometry as G  # noqa: E402
from cathedral_engine import histories as HS  # noqa: E402
from cathedral_engine.fields import Q5  # noqa: E402
from flint import fmpq, fmpq_mat  # noqa: E402

CHECKS = []
T0 = time.time()


def ok(cond, msg):
    if not cond:
        raise SystemExit("FAIL: " + msg)
    CHECKS.append(msg)


# ============================================================================ Part A: characters and the census
TAB = G.a5_character_table()
CL, SZ, IRR, CHI = TAB["classes"], TAB["sizes"], TAB["irreps"], TAB["table"]
ROTS = G.a5_rotations()
CLS = [G.a5_class_of(R) for _, R in ROTS]
VPERM = [g for g, _ in ROTS]
FACES = G.icosahedron()["faces"]
_fidx = {frozenset(f): i for i, f in enumerate(FACES)}
FPERM = [tuple(_fidx[frozenset(g[v] for v in f)] for f in FACES) for g in VPERM]
CPERM = list(HS.a5_on_codes())
ok(len(CPERM) == 60 and len(set(map(tuple, CPERM))) == 60, "A0: the 60 rotations act faithfully on the 64 codes")


def perm_char(perms):
    seen = {}
    for p, c in zip(perms, CLS):
        seen.setdefault(c, set()).add(sum(1 for i, j in enumerate(p) if i == j))
    ok(all(len(v) == 1 for v in seen.values()), "A1: the permutation character is a class function")
    return {c: Q5(next(iter(seen[c]))) for c in CL}


def dec(chi):
    d = G.decompose_character(chi)                 # asserts non-negative integer multiplicities
    return tuple(d.get(x, 0) for x in IRR)


def char_of(vec):
    return {c: sum((CHI[c][x] * m for x, m in zip(IRR, vec)), Q5(0)) for c in CL}


# the incidence C (20 x 12) is A5-equivariant and injective, so face = im C (+) hidden 8 as A5-modules
Cinc = G.icosahedron()["C"]
ok(all(Cinc[fp[f]][g[v]] == Cinc[f][v] for g, fp in zip(VPERM, FPERM) for f in range(20) for v in range(12)),
   "A2: the face-vertex incidence C is A5-equivariant")
ok(fmpq_mat(20, 12, [fmpq(x.numerator, x.denominator) for r in Cinc for x in r]).rank() == 12,
   "A3: C is injective (rank 12), so hidden 8 = face 20 - vertex 12 as A5-characters")

chi_v, chi_f, chi_c = perm_char(VPERM), perm_char(FPERM), perm_char(CPERM)
CARRIERS = {
    "vertex12": chi_v,
    "face20": chi_f,
    "hidden8": {c: chi_f[c] - chi_v[c] for c in CL},
    "End4": {c: CHI[c]["4"] * CHI[c]["4"] for c in CL},
    "codes64": chi_c,
}
NV = {k: dec(v) for k, v in CARRIERS.items()}
ok(NV["vertex12"] == (1, 1, 1, 0, 1), "A4: vertex 12 = 1+3+3'+5")
ok(NV["face20"] == (1, 1, 1, 2, 1), "A5: face 20 = 1+3+3'+2*4+5")
ok(NV["hidden8"] == (0, 0, 0, 2, 0), "A6: hidden 8 = 2*4")
ok(NV["End4"] == (1, 1, 1, 1, 1), "A7: End(4) = 4 (x) 4 = 1+3+3'+4+5")
ok(NV["codes64"] == (4, 4, 4, 4, 4), "A8: codes 64 = 4*(1+3+3'+4+5) (character (64, 0, 4, 4, 4))")
ok([chi_c[c] for c in CL] == [Q5(64), Q5(0), Q5(4), Q5(4), Q5(4)], "A9: code permutation character (64,0,4,4,4)")


# ---- su(3) irreps: Laurent polynomial s_lambda(z, 1, 1/z) by Jacobi-Trudi
def lmul(P, Q):
    out = {}
    for a, x in P.items():
        for b, y in Q.items():
            out[a + b] = out.get(a + b, 0) + x * y
    return {k: v for k, v in out.items() if v}


def ladd(*Ps):
    out = {}
    for s, P in Ps:
        for k, v in P.items():
            out[k] = out.get(k, 0) + s * v
    return {k: v for k, v in out.items() if v}


def hcomp(k):
    if k < 0:
        return {}
    out = {}
    for a in range(k + 1):
        for c in range(k - a + 1):
            out[a - c] = out.get(a - c, 0) + 1
    return out


def schur(p, q):
    lam = (p + q, q, 0)
    M = [[hcomp(lam[i] - i + j) for j in range(3)] for i in range(3)]
    t1 = lmul(M[0][0], ladd((1, lmul(M[1][1], M[2][2])), (-1, lmul(M[1][2], M[2][1]))))
    t2 = lmul(M[0][1], ladd((1, lmul(M[1][0], M[2][2])), (-1, lmul(M[1][2], M[2][0]))))
    t3 = lmul(M[0][2], ladd((1, lmul(M[1][0], M[2][1])), (-1, lmul(M[1][1], M[2][0]))))
    return ladd((1, t1), (-1, t2), (1, t3))


def dimV(p, q):
    return (p + 1) * (q + 1) * (p + q + 2) // 2


SIGMAS = ("1", "3", "3'")


def tval(sigma, c):
    return Q5(2) if sigma == "1" else CHI[c][sigma] - 1      # 2 cos(theta) of sigma(g)


def eval_at(P, t):
    top = max(P)
    Cm = [Q5(2), t]
    while len(Cm) <= top:
        Cm.append(t * Cm[-1] - Cm[-2])
    return P.get(0, 0) * Q5(1) + sum((Cm[m] * P.get(m, 0) for m in range(1, top + 1)), Q5(0))


REAL_IRREPS = []          # (label, kind, dim_R, P)
for p in range(0, 13):
    for q in range(0, p + 1):
        kind = "real" if p == q else "complex"
        dR = dimV(p, q) * (1 if kind == "real" else 2)
        if dR > 64 or (p, q) == (0, 0):
            continue
        P = schur(p, q)
        ok(sum(P.values()) == dimV(p, q), f"B1: Weyl dimension of V({p},{q})")
        ok(all(P.get(m, 0) == P.get(-m, 0) for m in P), f"B2: V({p},{q}) character symmetric in z <-> 1/z")
        ok(all(P.get(j, 0) - P.get(j + 1, 0) >= 0 for j in range(max(P) + 1)),
           f"B3: V({p},{q}) restricts to the principal SO(3) with non-negative spin multiplicities")
        REAL_IRREPS.append((f"V({p},{q})" if kind == "real" else f"V({p},{q})_R", kind, dR, P))
ok(all(dimV(p, 0) * 2 > 64 for p in (7,)) and dimV(4, 1) * 2 > 64 and dimV(3, 2) * 2 > 64 and dimV(4, 4) > 64,
   "B4: list of real su(3) irreps with dim <= 64 is complete (dim V(p,q) increases in p and q)")
ok(sorted(d for _, _, d, _ in REAL_IRREPS) == [6, 8, 12, 20, 27, 30, 30, 42, 48, 56, 64],
   "B5: the nontrivial real su(3) irreps of dim <= 64 have dims 6,8,12,20,27,30,30,42,48,56,64")

BASE = {}                 # (sigma, label) -> multiplicity vector of b_R = real A5 character of R o sigma
for s in SIGMAS:
    for lab, kind, dR, P in REAL_IRREPS:
        chi = {c: eval_at(P, tval(s, c)) * (1 if kind == "real" else 2) for c in CL}
        BASE[(s, lab)] = dec(chi)
        ok(sum(m * int(CHI["1"][x].a) for m, x in zip(BASE[(s, lab)], IRR)) == dR, f"B6: dim check {s} {lab}")
ok(BASE[("3", "V(1,1)")] == (0, 1, 0, 0, 1) and BASE[("3'", "V(1,1)")] == (0, 0, 1, 0, 1),
   "B7: adjoint su(3) o sigma = sigma + 5 (sigma = 3, 3')")
ok(BASE[("3", "V(1,0)_R")] == (0, 2, 0, 0, 0) and BASE[("3", "V(2,0)_R")] == (2, 0, 0, 0, 2),
   "B8: (C^3)_R o 3 = 2*3, (Sym^2 C^3)_R o 3 = 2*(1+5)")
ok(BASE[("3", "V(2,2)")] == (1, 0, 1, 2, 3), "B9: 27 o 3 = 1+3'+2*4+3*5")


def tensor_irr(vec, x):
    """multiplicity vector of (character vec) * chi_x."""
    return dec({c: char_of(vec)[c] * CHI[c][x] for c in CL})


TENS = {(s, lab): [tensor_irr(BASE[(s, lab)], x) for x in IRR] for s in SIGMAS for lab, _, _, _ in REAL_IRREPS}


def vadd(a, b, s=1):
    return tuple(x + s * y for x, y in zip(a, b))


def leq(a, b):
    return all(x <= y for x, y in zip(a, b))


def mult_options(s, lab, cap):
    """all non-zero multiplicity vectors m (A5-module c_R) with b_R (x) c_R <= cap."""
    rows = TENS[(s, lab)]
    out = []

    def rec(i, m, used):
        if i == 5:
            if any(m):
                out.append((tuple(m), used))
            return
        k = 0
        while True:
            u = used
            for _ in range(k):
                u = vadd(u, rows[i])
            if not leq(u, cap):
                break
            rec(i + 1, m + [k], u)
            k += 1
    rec(0, [], (0,) * 5)
    return out


def census(nv):
    """all data (sigma, {R: c_R}) for the A5-module nv; returns list of (sigma, tuple((lab, m)), c_1, d)."""
    so_inv = sum(n * (n - 1) // 2 for n in nv)
    res = []
    kinds = {lab: kind for lab, kind, _, _ in REAL_IRREPS}
    for s in SIGMAS:
        labs = [lab for lab, _, dR, _ in REAL_IRREPS if dR <= sum(n * int(CHI["1"][x].a) for n, x in zip(nv, IRR))]

        def rec(i, cap, chosen):
            if i == len(labs):
                if chosen:
                    zinv = sum(n * (n - 1) // 2 for n in cap)
                    for lab, m in chosen:
                        zinv += sum(x * (x - 1) // 2 for x in m) if kinds[lab] == "real" else sum(x * x for x in m)
                    d = so_inv - zinv
                    ok(d >= 0, "C0: orbit dimension is non-negative")
                    res.append((s, tuple(chosen), cap, d))
                return
            rec(i + 1, cap, chosen)
            for m, used in mult_options(s, labs[i], cap):
                rec(i + 1, vadd(cap, used, -1), chosen + [(labs[i], m)])
        rec(0, nv, [])
    return res


def fmt_rep(m):
    parts = []
    for x, k in zip(IRR, m):
        if k:
            parts.append(x if k == 1 else f"{k}*{x}")
    return "+".join(parts) if parts else "0"


CENSUS = {k: census(v) for k, v in NV.items()}
for k in ("vertex12", "face20", "End4"):
    got = sorted((s, ch) for s, ch, _, _ in CENSUS[k])
    ok(got == [("3", (("V(1,1)", (1, 0, 0, 0, 0)),)), ("3'", (("V(1,1)", (1, 0, 0, 0, 0)),))],
       f"C1: {k}: exactly two data, adjoint (x) trivial on sigma+5 for sigma = 3 and 3', and nothing else")
    ok(all(d == 0 for *_, d in CENSUS[k]), f"C2: {k}: both data have orbit dimension 0")
ok(CENSUS["hidden8"] == [], "C3: hidden 8 = 2*4 admits no A5-stable su(3) at all (Corollary 5 re-derived by characters)")
ok(all(s != "1" for k in CENSUS for s, *_ in CENSUS[k]), "C4: sigma = 1 never occurs (it needs a multiplicity >= 6)")
c64 = CENSUS["codes64"]
n3 = sum(1 for s, *_ in c64 if s == "3")
n3p = sum(1 for s, *_ in c64 if s == "3'")
ok(n3 == n3p and n3 > 0, "C5: codes 64: the census is symmetric under 3 <-> 3' (outer automorphism of A5)")
lines64 = sorted(f"{s}|" + ";".join(f"{lab}x[{fmt_rep(m)}]" for lab, m in ch) + f"|1x[{fmt_rep(c1)}]|d={d}"
                 for s, ch, c1, d in c64)
DIGEST64 = hashlib.sha256("\n".join(lines64).encode()).hexdigest()[:16]
used_R = sorted({lab for _, ch, _, _ in c64 for lab, _ in ch})
dist = {}
for *_, d in c64:
    dist[d] = dist.get(d, 0) + 1
adj_only = [x for x in c64 if [lab for lab, _ in x[1]] == ["V(1,1)"] and x[1][0][1] == (1, 0, 0, 0, 0)]
ok(len(adj_only) == 2 and all(d == 6 for *_, d in adj_only),
   "C6: codes 64: the 'adjoint once' datum (8 (x) 1 + trivial) has orbit dimension 30 - 24 = 6 for each sigma "
   "(a line in the R^4 multiplicity space of sigma and one in that of 5: RP^3 x RP^3)")

# ============================================================================ Part B: explicit g_sigma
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


def krank(vectors):
    """rank over Q(sqrt5) of a list of equal-length Q5 vectors."""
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
    A = fmpq_mat(n, n, [X.A[inv[i], inv[j]] for i in range(n) for j in range(n)])
    B = fmpq_mat(n, n, [X.B[inv[i], inv[j]] for i in range(n) for j in range(n)])
    return KM(A, B)


# model su(3) = so(3) + Sym^2_0(R^3), [(A,S),(A',S')] = ([A,A'] - [S,S'], [A,S'] - [A',S])
def mat3(f):
    return [[Fr(f(i, j)) for j in range(3)] for i in range(3)]


HAT = [mat3(lambda i, j, a=a: (1 if (i, j) == ((a + 2) % 3, (a + 1) % 3) else -1 if (i, j) == ((a + 1) % 3, (a + 2) % 3) else 0))
       for a in range(3)]
SYM = [mat3(lambda i, j: int((i, j) in ((0, 1), (1, 0)))), mat3(lambda i, j: int((i, j) in ((0, 2), (2, 0)))),
       mat3(lambda i, j: int((i, j) in ((1, 2), (2, 1)))), mat3(lambda i, j: (i == j == 0) - (i == j == 1)),
       mat3(lambda i, j: (i == j == 1) - (i == j == 2))]


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def msub(a, b):
    return [[a[i][j] - b[i][j] for j in range(3)] for i in range(3)]


def mcom(a, b):
    return msub(mm(a, b), mm(b, a))


def coords(A, S):
    """coordinates (x1..x3, s1..s5) of (A, S) in the basis HAT, SYM."""
    ok(all(A[i][j] == -A[j][i] for i in range(3) for j in range(3)), "M0: so(3) part antisymmetric")
    ok(all(S[i][j] == S[j][i] for i in range(3) for j in range(3)) and sum(S[i][i] for i in range(3)) == 0,
       "M1: Sym part symmetric traceless")
    return [A[2][1], A[0][2], A[1][0], S[0][1], S[0][2], S[1][2], S[0][0], -S[2][2]]


Z3 = [[Fr(0)] * 3 for _ in range(3)]
BASIS8 = [(h, Z3) for h in HAT] + [(Z3, s) for s in SYM]
for k, (A, S) in enumerate(BASIS8):
    c = coords(A, S)
    ok(c == [Fr(int(i == k)) for i in range(8)], "M2: coordinate map inverts the basis")
AD = []                                           # ad of each basis element, 8x8 rational
for (A, S) in BASIS8:
    cols = []
    for (A2, S2) in BASIS8:
        cols.append(coords(msub(mcom(A, A2), mcom(S, S2)), msub(mcom(A, S2), mcom(A2, S))))
    AD.append([[cols[j][i] for j in range(8)] for i in range(8)])


def build_g(points, perms):
    """transported adjoint g_3 on R^N (N = len(points)) for the geometric sigma = 3; returns (gens, t, E3, E5)."""
    N = len(points)
    E3 = KM.of([[Q5.coerce(x) for x in p] for p in points])
    E5 = KM.of([[sum((Q5.coerce(p[i]) * S[i][j] * Q5.coerce(p[j]) for i in range(3) for j in range(3)), Q5(0))
                 for S in SYM] for p in points])
    G3, G5 = E3.T() * E3, E5.T() * E5
    a0 = G3.entry(0, 0)
    ok((G3 - KM.of([[a0 if i == j else 0 for j in range(3)] for i in range(3)])).zero(),
       f"P0[{N}]: E3^T E3 = alpha I (Schur on the 3)")
    trg = [[sum(SYM[k][i][j] * SYM[l][j][i] for i in range(3) for j in range(3)) for l in range(5)] for k in range(5)]
    b0 = G5.entry(0, 0) * Q5(Fr(1, 1) / trg[0][0])
    ok((G5 - KM.of(trg) * b0).zero(), f"P1[{N}]: E5^T E5 = beta tr(S S') (Schur on the 5)")
    ok(not a0.is_zero() and not b0.is_zero(), f"P2[{N}]: the 3 and 5 embeddings are injective")
    E3p = kinv(G3) * E3.T()
    E5p = kinv(G5) * E5.T()
    for g, p in zip([R for _, R in ROTS], perms):
        RR = KM.of(g)
        ok((permute_rows(E3, p) - E3 * RR).zero(), f"P3[{N}]: P_g E3 = E3 R_g (sigma = 3 equivariance)")
    def blk(M, r0, r1, c0, c1):
        return KM.of([[M[i][j] for j in range(c0, c1)] for i in range(r0, r1)])
    gens_rot, parts = [], []
    for k in range(3):
        a, d = blk(AD[k], 0, 3, 0, 3), blk(AD[k], 3, 8, 3, 8)
        gens_rot.append(E3 * a * E3p + E5 * d * E5p)
    for k in range(3, 8):
        b, c = blk(AD[k], 0, 3, 3, 8), blk(AD[k], 3, 8, 0, 3)
        parts.append((E3 * b * E5p, E5 * c * E3p))
    # t = lambda^2 from antisymmetry: (E3 b E5p)^T = - t (E5 c E3p)
    X, Y = parts[0]
    XT = X.T()
    t = None
    for i in range(N):
        for j in range(N):
            y = Y.entry(i, j)
            if not y.is_zero():
                t = -XT.entry(i, j) * Q5(y.a / y.norm(), -y.b / y.norm())
                break
        if t is not None:
            break
    ok(t is not None and t > 0, f"P4[{N}]: the relative scale t = lambda^2 is positive")
    gens = gens_rot + [X + Y * t for X, Y in parts]
    return gens, t, E3, E5


def permute_rows(M, p):
    n, m = M.A.nrows(), M.A.ncols()
    inv = [0] * n
    for i, j in enumerate(p):
        inv[j] = i
    return KM(fmpq_mat(n, m, [M.A[inv[i], j] for i in range(n) for j in range(m)]),
              fmpq_mat(n, m, [M.B[inv[i], j] for i in range(n) for j in range(m)]))


def a5_generators(perms):
    """two of the given permutations that generate the whole group (order 60 by closure)."""
    ident = tuple(range(len(perms[0])))
    for i in range(len(perms)):
        for j in range(len(perms)):
            a, b = tuple(perms[i]), tuple(perms[j])
            grp, frontier = {ident}, [ident]
            while frontier:
                new = []
                for x in frontier:
                    for y in (a, b):
                        z = tuple(y[x[k]] for k in range(len(x)))
                        if z not in grp:
                            grp.add(z); new.append(z)
                frontier = new
            if len(grp) == 60:
                return a, b
    raise SystemExit("FAIL: no generating pair")


def check_algebra(name, gens, perms, iso_proj_sign):
    N = gens[0].A.nrows()
    ok(all((X + X.T()).zero() for X in gens), f"L1[{name}]: all 8 generators antisymmetric (g in so({N}), compact)")
    base = [X.vec() for X in gens]
    ok(krank(base) == 8, f"L2[{name}]: dim g = 8")
    brs = [br(gens[i], gens[j]).vec() for i in range(8) for j in range(i + 1, 8)]
    ok(krank(base + brs) == 8, f"L3[{name}]: [g, g] in g (closed)")
    ok(krank(brs) == 8, f"L4[{name}]: [g, g] = g (centre 0: compact semisimple of dim 8, hence su(3))")
    a, b = a5_generators(perms)
    moved = [permute(X, p).vec() for p in (a, b) for X in gens]
    ok(krank(base + moved) == 8, f"L5[{name}]: A5-stable (two generators of the 60 rotations)")
    flipped = [(iso_proj_sign * X * iso_proj_sign).vec() for X in gens]
    ok(krank(base + flipped) == 8, f"L6[{name}]: D g D = g for D = I - 2 P_5 (sign normal form: g is unique)")
    return base


RESULTS_B = {}
V = [tuple(Q5.coerce(x) for x in p) for p in G.vertices("icosahedron")]
CENT = [tuple(V[f[0]][i] + V[f[1]][i] + V[f[2]][i] for i in range(3)) for f in FACES]
for name, pts, perms in (("vertex12", V, VPERM), ("face20", CENT, FPERM)):
    gens, t, E3, E5 = build_g(pts, perms)
    N = len(pts)
    P5 = E5 * kinv(E5.T() * E5) * E5.T()
    Dm = KM.of([[1 if i == j else 0 for j in range(N)] for i in range(N)]) - P5 * Q5(2)
    ok(not P5.zero() and (P5 * P5 - P5).zero(), f"P5[{name}]: P_5 is a projector")
    b3 = check_algebra(name + ",sigma=3", gens, perms, Dm)
    gens_c = [X.conj() for X in gens]
    ok(t.conj() > 0, f"P6[{name}]: Galois conjugate scale t' = conj(t) > 0")
    b3p = check_algebra(name + ",sigma=3'", gens_c, perms, Dm.conj())
    ok(krank(b3 + b3p) > 8, f"L7[{name}]: g_3 != g_3' (different subspaces)")
    E3c = E3.conj()
    ok(all((X * E3c).zero() for X in gens) and all((X * E3).zero() for X in gens_c),
       f"L8[{name}]: g_3 kills the 3' level and g_3' kills the 3 level")
    one = KM.of([[1] for _ in range(N)])
    ok(all((X * one).zero() for X in gens + gens_c), f"L9[{name}]: g_sigma kills the constants")
    RESULTS_B[name] = (gens, gens_c, t, E3)

# ============================================================================ Part C: face 20, W and u(1) + su(3)
def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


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
ok((W + W.T()).zero() and not W.zero(), "W1: W (Q101 face Hodge, sign rule sign(sum_k v_k.(c_i x c_j))) is antisymmetric, nonzero")
ok(all(permute(W, p).vec() == W.vec() for p in FPERM), "W2: W is invariant under all 60 rotations")


def so_inv_dim(perms):
    tot = Fr(0)
    for p in perms:
        chi = sum(1 for i, j in enumerate(p) if i == j)
        p2 = [p[p[i]] for i in range(len(p))]
        chi2 = sum(1 for i, j in enumerate(p2) if i == j)
        tot += Fr(chi * chi - chi2, 2)
    return tot / 60


ok(so_inv_dim(VPERM) == 0, "W3: dim so(12)^A5 = 0 (no A5-stable u(1) on the vertex space)")
ok(so_inv_dim(FPERM) == 1, "W4: dim so(20)^A5 = 1, hence so(20)^A5 = R W")
ok(so_inv_dim(CPERM) == 30, "W5: dim so(64)^A5 = 30 (orthogonal A5-commutant of the codes is O(4)^5)")
gens, gens_c, _, _ = RESULTS_B["face20"]
ok(all((X * W).zero() and (W * X).zero() for X in gens + gens_c),
   "W6: X W = W X = 0 for X in g_3, g_3' (disjoint supports), so [W, g_sigma] = 0")

# ---- Part C2: the su(2) factor. z := centraliser of R W + g_3' in so(face 20); A5-stable su(2) typed 3 inside z.
E3f = RESULTS_B["face20"][3]
Ph = KM.of(G.icosahedron()["Ph"])
ok((W * W + Ph * Q5(15)).zero(), "S0: W^2 = -15 Ph (J = W/sqrt15 is a complex structure on the hidden 8)")
centraliser_of = gens_c + [W]
cols = []
pairs_ij = [(i, j) for i in range(20) for j in range(i + 1, 20)]
for (i, j) in pairs_ij:
    E = KM.of([[(1 if (r, c) == (i, j) else -1 if (r, c) == (j, i) else 0) for c in range(20)] for r in range(20)])
    v = []
    for Y in centraliser_of:
        v += br(E, Y).vec()
    cols.append(v)
dim_z = 190 - krank(cols)
ok(dim_z == 22, "S1: dim z(R W + g_3') = 22 = dim so(1+3) + dim u(4) (exact linear solve over Q(sqrt5))")
# A5-character of z = Lambda^2(1+3) + (4 (x) 4) (u(4) on the hidden 8 = Herm(4 (x) C) = Sym^2 4 + Lambda^2 4)
sq = {c: G.a5_class_of([[sum(R[i][k] * R[k][j] for k in range(3)) for j in range(3)] for i in range(3)])
      for c, (_, R) in zip(CLS, ROTS)}
chi13 = {c: 1 + CHI[c]["3"] for c in CL}
chi_z = {c: (chi13[c] * chi13[c] - chi13[sq[c]]) * Q5(Fr(1, 2)) + CHI[c]["4"] * CHI[c]["4"] for c in CL}
ok(dec(chi_z) == (1, 3, 1, 1, 1) and sum(m * int(CHI["1"][x].a) for m, x in zip(dec(chi_z), IRR)) == 22,
   "S2: z = 1+3*3+3'+4+5 as an A5-module: Hom_A5(3, z) has dimension 3")
alpha = (E3f.T() * E3f).entry(0, 0)
E3fp = kinv(E3f.T() * E3f) * E3f.T()
one20 = KM.of([[1] for _ in range(20)])


def hat(x):
    return KM.of([[0, -x[2], x[1]], [x[2], 0, -x[0]], [-x[1], x[0], 0]])


def colvec(x):
    return KM.of([[xi] for xi in x])


def f1(x):
    return E3f * hat(x) * E3fp


def f2(x):
    u = E3f * colvec(x)
    return u * one20.T() - one20 * u.T()


O1 = [[[0] * 20 for _ in range(20)] for _ in range(12)]
for i in range(20):
    for j in range(20):
        common = set(FACES[i]) & set(FACES[j])
        if i != j and len(common) == 2:
            n = cross(CENT[i], CENT[j])
            for k in common:
                y = dot(V[k], n)
                ok(not y.is_zero(), "S3: pentagon orientation nonzero")
                O1[k][i][j] = y.sign()
O1m = [KM.of(O) for O in O1]


def f3(x):
    Xx = None
    for k in range(12):
        term = O1m[k] * dot(V[k], x)
        Xx = term if Xx is None else Xx + term
    Z = Ph * Xx * Ph
    return (Z - W * Z * W * Q5(Fr(1, 15))) * Q5(Fr(1, 2))


E = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
F = {name: [fn(e) for e in E] for name, fn in (("f1", f1), ("f2", f2), ("f3", f3))}
ok(all((X + X.T()).zero() for L in F.values() for X in L), "S4: f1, f2, f3 take values in so(20)")
ok(all(br(X, Y).zero() for L in F.values() for X in L for Y in centraliser_of),
   "S5: f1, f2, f3 take values in z (commute with g_3' and with W)")
ok(krank([X.vec() for L in F.values() for X in L]) == 9, "S6: f1, f2, f3 are independent: they span Hom_A5(3, z)")
ia, ib = [FPERM.index(p) for p in a5_generators(FPERM)]
for idx in (ia, ib):
    Rg, p = ROTS[idx][1], FPERM[idx]
    for name, fn in (("f1", f1), ("f2", f2), ("f3", f3)):
        for e in E:
            Re = tuple(sum((Q5.coerce(Rg[r][c]) * e[c] for c in range(3)), Q5(0)) for r in range(3))
            ok((fn(Re) - permute(fn(e), p)).zero(), f"S7: {name}(R_g x) = P_g {name}(x) P_g^T (A5-equivariant, typed 3)")


def crossv(a, b):
    return cross(a, b)


def coeff(X, Y):
    """the scalar s with X = s Y (asserted)."""
    for i in range(20):
        for j in range(20):
            y = Y.entry(i, j)
            if not y.is_zero():
                s = X.entry(i, j) * Q5(y.a / y.norm(), -y.b / y.norm())
                ok((X - Y * s).zero(), "S8: bracket is a multiple of the predicted element")
                return s
    raise SystemExit("FAIL: zero reference")


kap = coeff(br(f2(E[0]), f2(E[1])), f1(crossv(E[0], E[1])))
mu = coeff(br(f3(E[0]), f3(E[1])), f3(crossv(E[0], E[1])))
for a in range(3):
    for b in range(3):
        x, y = E[a], E[b]
        z = crossv(x, y)
        ok((br(f1(x), f1(y)) - f1(z)).zero(), "S9: [f1 x, f1 y] = f1(x cross y)")
        ok((br(f1(x), f2(y)) - f2(z)).zero(), "S10: [f1 x, f2 y] = f2(x cross y)")
        ok((br(f2(x), f2(y)) - f1(z) * kap).zero(), "S11: [f2 x, f2 y] = kappa f1(x cross y)")
        ok((br(f3(x), f3(y)) - f3(z) * mu).zero(), "S12: [f3 x, f3 y] = mu f3(x cross y)")
        ok(br(f1(x), f3(y)).zero() and br(f2(x), f3(y)).zero(), "S13: f3 commutes with f1 and f2")
ok(kap > 0 and kap == alpha * 20, "S14: kappa = 20 alpha > 0 (so su(2)_L, su(2)_R need sqrt(kappa))")
ok(not mu.is_zero(), "S15: mu != 0 (the 3 in u(4) is an su(2), not abelian)")
# f = a f1 + b f2 + c f3 is a Lie hom (R^3, cross) -> z  iff  a = a^2 + kappa b^2, b = 2ab, c = mu c^2.
# real solutions: (a, b) in {(0,0), (1,0), (1/2, +-1/(2 sqrt kappa))}, c in {0, 1/mu}: 8, of which 7 are nonzero.
N_SU2 = len([(ab, c) for ab in ("00", "10", "h+", "h-") for c in ("0", "1/mu") if (ab, c) != ("00", "0")])
ok(N_SU2 == 7, "S16: exactly 7 A5-stable su(2) typed 3 in z, hence 7 A5-stable u(1)+su(2)+su(3) with typing 1;3;3'+5")

# ============================================================================ report
print("A5-STABLE su(3) CENSUS (exact):")
for k in ("vertex12", "face20", "hidden8", "End4"):
    print(f"  {k:9s} = {fmt_rep(NV[k]):22s} data: " +
          (", ".join(f"sigma={s}: " + " + ".join(f"{lab}x[{fmt_rep(m)}]" for lab, m in ch) + f" + 1x[{fmt_rep(c1)}] (d={d})"
                     for s, ch, c1, d in CENSUS[k]) or "none"))
print(f"  codes64   = {fmt_rep(NV['codes64'])}: {len(c64)} data ({n3} with sigma=3, {n3p} with sigma=3'); "
      f"su(3) irreps used: {', '.join(used_R)}; orbit dims d: {dict(sorted(dist.items()))}; sha256[:16] {DIGEST64}")
for name in ("vertex12", "face20"):
    print(f"  explicit g_3, g_3' on {name}: t = lambda^2 = {RESULTS_B[name][2]}")
print(f"  su(2) factor on face20: dim z(RW + g_3') = {dim_z}; kappa = {kap}; mu = {mu}; A5-stable su(2) typed 3: {N_SU2}")
print("THEOREM (exact): vertex 12, face 20 and End(4) each carry exactly two A5-stable su(3) (the adjoint on sigma+5, "
      "sigma = 3, 3'), each unique; the hidden 8 carries none; so(face 20)^A5 = R W and the A5-stable u(1)+su(3) in "
      "so(face 20) are exactly R W + g_3 and R W + g_3'; with typing 1;3;3'+5 there are exactly 7 A5-stable "
      "u(1)+su(2)+su(3) in so(face 20), all containing R W + g_3'.")
if "--list64" in sys.argv:
    print("\n".join(lines64))
print(f"PASS: {len(CHECKS)} checks in {time.time() - T0:.1f} s (sandbox or CI, exact over Q and Q(sqrt5))")
