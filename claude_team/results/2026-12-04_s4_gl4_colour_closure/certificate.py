#!/usr/bin/env python3
"""Certificate for s4.gl4_colour_closure (P4.1). Exits non-zero on failure and prints what it proved.

Question (claude_team/PROGRAMME.md, P4.1). The registry types End(4) of the hidden quartet as
1_Y + 3_W + (3' + 5)_C + 4_g (Q23; built in charged_gauge_join.py, lines 131-201). Does the native commutator of
End(4) = gl(4, R) close the colour-typed 3' + 5 into su(3)?

Exact part (arithmetic in Q(sqrt5) over exact rationals; no floating point anywhere in E1-E9):
  E1  the real 4-dim irrep rho of A5 on the sum-zero hyperplane of Q^5 (basis f_i = e_i - e_5): integer matrices,
      a homomorphism, character (4,0,1,-1,-1), irreducible; invariant Gram matrix G = I + J.
  E2  character table orthonormality; End(4) character (16,0,1,1,1) = 1+3+3'+4+5, multiplicity-free.
  E3  isotypic projectors of End(4) over Q(sqrt5): ranks 1,3,3,4,5, idempotent, pairwise annihilating, sum = identity,
      commuting with Ad(A5); 1 = span(I); 3+3' = so(4,G); 1+4+5 = the G-symmetric matrices.
  E4  bracket table: rank of X (x) Y -> P_nu [X, Y] for every pair of isotypic components and every target.
  E5  direct Lie closure (span + commutators until stable) of all 32 A5-invariant subspaces. Exactly 10 are Lie
      subalgebras: 0, 1, 3, 3', 1+3, 1+3', 3+3', 1+3+3', 3+3'+4+5 = sl(4), 1+3+3'+4+5 = gl(4).
      3'+5 is not one: P_4 [3', 5] != 0. Lie closure of 3'+5 = sl(4) (dim 15); of 1+3+3'+5 = gl(4) (dim 16).
  E6  the trace form tr(XY): negative definite on 3 and 3', positive definite on 4 and 5, distinct blocks orthogonal;
      on 3'+5 its signature is (5 positive, 3 negative). Killing forms of the subalgebras 3 and 3' are negative definite.
  E7  the odd permutation tau = (1 2) normalises rho(A5); Ad(tau) maps 3 -> 3', 3' -> 3 and fixes 1, 4, 5,
      and the computed bracket table is symmetric under 3 <-> 3'.
  E8  Weyl dimension formula for sl(3): the irreducible representations of dimension <= 4 are 1, 3, 3bar only, and the
      only 4-dim representation isomorphic to its complex conjugate is 4 x trivial (input to Theorem B of RESULT.md).
  E9  P4.2 set-up: for V = 1+3+3'+5, dim Hom_A5(Lambda^2 V, V) = 14 (into 1: 0, into 3: 5, into 3': 5, into 5: 4).
Native part (the archived registry charged_gauge_join_operators.npz, float64):
  N1  archived A5_V4 = T rho T^-1 with T = Q4^T F (Q4 = archived orthonormal basis): the same representation.
  N2  the archived End(4) projectors are the exact projectors transported by T.
  N3  the registry's 8 colour response matrices (A5_gauge_response_basis columns 4..11) have gl(4) commutators with a
      nonzero component on the archived geometry 4 (A5_geometry_response_basis); no real multiple of the archived
      su(3) structure constants reproduces them. The 3 weak matrices close on their own span; Y = I/2 is central.
"""
from __future__ import annotations

import itertools
import sys
import time
from pathlib import Path

try:  # exact rationals: python-flint if present, else the standard library
    from flint import fmpq as _Rat
except Exception:  # pragma: no cover
    from fractions import Fraction as _Rat

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
REGISTRY = REPO / "research_archive/2026-10-17_original_oct08_source/combined_source_work/gauge/charged_gauge_join_operators.npz"

FAILED: list[str] = []


def check(name: str, cond: bool, detail: str = "") -> None:
    print(("  ok    " if cond else "  FAIL  ") + name + (f"   [{detail}]" if detail else ""))
    if not cond:
        FAILED.append(name)


def Q(n: int, d: int = 1):
    return _Rat(n, d)


Q0 = Q(0)


class K:
    """Exact element a + b*sqrt(5) of Q(sqrt5), a and b rational."""

    __slots__ = ("a", "b")

    def __init__(self, a, b=Q0):
        self.a = a
        self.b = b

    def __add__(self, o):
        return K(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        return K(self.a - o.a, self.b - o.b)

    def __mul__(self, o):
        return K(self.a * o.a + 5 * self.b * o.b, self.a * o.b + self.b * o.a)

    def __neg__(self):
        return K(-self.a, -self.b)

    def nz(self) -> bool:
        return self.a != 0 or self.b != 0

    def eq(self, o) -> bool:
        return self.a == o.a and self.b == o.b

    def inv(self):
        n = self.a * self.a - 5 * self.b * self.b  # never 0 for a nonzero element: sqrt5 is irrational
        return K(self.a / n, -self.b / n)

    def scale(self, n):
        return K(self.a * n, self.b * n)

    def sign(self) -> int:
        a, b = self.a, self.b
        sa, sb = (a > 0) - (a < 0), (b > 0) - (b < 0)
        if sa == 0:
            return sb
        if sb == 0 or sa == sb:
            return sa
        return sa if a * a > 5 * b * b else sb

    def to_float(self) -> float:
        return float(self.a.p) / float(self.a.q) + 5 ** 0.5 * float(self.b.p) / float(self.b.q) if hasattr(self.a, "p") \
            else float(self.a) + 5 ** 0.5 * float(self.b)


ZERO, ONE = K(Q(0)), K(Q(1))
PHI = K(Q(1, 2), Q(1, 2))   # golden ratio (1 + sqrt5)/2
PSI = K(Q(1, 2), Q(-1, 2))  # 1 - phi


def kint(n: int) -> K:
    return K(Q(n))


# ----------------------------------------------------------------------------------------------- linear algebra over K
def kmatmul(A, B):
    m, l = len(B[0]), len(B)
    out = []
    for Ai in A:
        row = []
        for j in range(m):
            s = ZERO
            for t in range(l):
                x = Ai[t]
                if x.nz():
                    y = B[t][j]
                    if y.nz():
                        s = s + x * y
            row.append(s)
        out.append(row)
    return out


def kmatvec(A, v):
    return kmatmul(A, [[x] for x in v])


def col(A, j):
    return [r[j] for r in A]


class Span:
    """Incremental echelon basis over K. Each stored row is 1 at its pivot and 0 at every earlier pivot."""

    def __init__(self):
        self.rows: list[tuple[int, list]] = []

    def reduce(self, v):
        v = list(v)
        for piv, row in self.rows:
            c = v[piv]
            if c.nz():
                v = [x - c * y if y.nz() else x for x, y in zip(v, row)]
        return v

    def add(self, v) -> bool:
        v = self.reduce(v)
        for j, x in enumerate(v):
            if x.nz():
                xi = x.inv()
                self.rows.append((j, [y * xi if y.nz() else y for y in v]))
                return True
        return False

    @property
    def dim(self) -> int:
        return len(self.rows)

    def basis(self):
        return [r for _, r in self.rows]


def rank(vectors) -> int:
    s = Span()
    for v in vectors:
        s.add(v)
    return s.dim


def kinverse(A):
    n = len(A)
    M = [list(A[i]) + [ONE if i == j else ZERO for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c].nz())
        M[c], M[p] = M[p], M[c]
        iv = M[c][c].inv()
        M[c] = [x * iv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c].nz():
                f = M[r][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [row[n:] for row in M]


def signature(G):
    """(n_plus, n_minus) of a symmetric K-matrix by Gaussian elimination; raises on a zero pivot."""
    M = [list(r) for r in G]
    n = len(M)
    plus = minus = 0
    for k in range(n):
        d = M[k][k]
        if not d.nz():
            raise ArithmeticError("zero pivot")
        s = d.sign()
        plus += s > 0
        minus += s < 0
        di = d.inv()
        for i in range(k + 1, n):
            f = M[i][k] * di
            if f.nz():
                M[i] = [x - f * y for x, y in zip(M[i], M[k])]
    return plus, minus


# ------------------------------------------------------------------------------------- E1: the 4-dim irrep of A5 exactly
def compose(p, q):
    return tuple(p[q[i]] for i in range(5))


def inverse(p):
    return tuple(p.index(i) for i in range(5))


def rho(p):
    """Matrix of the permutation p (e_i -> e_p(i)) on the basis f_i = e_i - e_5 (i = 1..4) of the sum-zero hyperplane."""
    return [[(1 if p[i] == r else 0) - (1 if p[4] == r else 0) for i in range(4)] for r in range(4)]


def imatmul(A, B):
    return [[sum(A[i][t] * B[t][j] for t in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def transpose(A):
    return [list(r) for r in zip(*A)]


def kron(A, B):
    m = len(B)
    return [[A[i // m][j // m] * B[i % m][j % m] for j in range(len(A) * m)] for i in range(len(A) * m)]


def ad(p):
    """Conjugation X -> rho X rho^-1 on row-major vec(X): vec(A X B) = (A kron B^T) vec(X)."""
    return kron(rho(p), transpose(rho(inverse(p))))


def mat4(v):
    return [v[4 * i: 4 * i + 4] for i in range(4)]


def vec(M):
    return [x for r in M for x in r]


def bracket(u, v):
    X, Y = mat4(u), mat4(v)
    XY, YX = kmatmul(X, Y), kmatmul(Y, X)
    return [XY[i][j] - YX[i][j] for i in range(4) for j in range(4)]


def ktrace_prod(u, v):
    X, Y = mat4(u), mat4(v)
    s = ZERO
    for i in range(4):
        for j in range(4):
            if X[i][j].nz() and Y[j][i].nz():
                s = s + X[i][j] * Y[j][i]
    return s


LABELS = ["1", "3", "3'", "4", "5"]
DIMS = {"1": 1, "3": 3, "3'": 3, "4": 4, "5": 5}
CLASSES = ["e", "2", "3", "5A", "5B"]
SIZES = {"e": 1, "2": 15, "3": 20, "5A": 12, "5B": 12}
SQUARE = {"e": "e", "2": "e", "3": "3", "5A": "5B", "5B": "5A"}  # class of g^2
CHI = {  # the A5 character table; 5A = class of (1 2 3 4 5) (archive key 5), 5B = its square class (archive key -5)
    "1": [ONE, ONE, ONE, ONE, ONE],
    "3": [kint(3), kint(-1), ZERO, PHI, PSI],
    "3'": [kint(3), kint(-1), ZERO, PSI, PHI],
    "4": [kint(4), ZERO, ONE, kint(-1), kint(-1)],
    "5": [kint(5), ONE, kint(-1), ZERO, ZERO],
}


def inner(chi1, chi2) -> K:
    s = ZERO
    for k, c in enumerate(CLASSES):
        s = s + (chi1[k] * chi2[k]).scale(Q(SIZES[c], 60))
    return s


def main() -> int:
    t0 = time.time()
    print("s4.gl4_colour_closure — P4.1: the native gl(4) commutator on End(4) of the hidden quartet, by A5 type")

    # E1 -------------------------------------------------------------------------------------------------------------
    print("E1  the real 4-dim irrep of A5 (exact integer matrices)")
    perms = [p for p in itertools.permutations(range(5))
             if sum(p[i] > p[j] for i in range(5) for j in range(i + 1, 5)) % 2 == 0]
    check("A5 has 60 elements", len(perms) == 60)
    five = (1, 2, 3, 4, 0)
    class5a = {compose(compose(g, five), inverse(g)) for g in perms}

    def order(p):
        x, k = p, 1
        while x != tuple(range(5)):
            x, k = compose(p, x), k + 1
        return k

    def cls(p):
        o = order(p)
        return {1: "e", 2: "2", 3: "3"}[o] if o != 5 else ("5A" if p in class5a else "5B")

    classes = {p: cls(p) for p in perms}
    check("class sizes 1, 15, 20, 12, 12", all(sum(1 for p in perms if classes[p] == c) == SIZES[c] for c in CLASSES))
    R = {p: rho(p) for p in perms}
    check("rho is a homomorphism (all 3600 products)",
          all(imatmul(R[p], R[q]) == R[compose(p, q)] for p in perms for q in perms))
    chi_rho = {c: sum(R[p][i][i] for i in range(4)) for p, c in classes.items()}
    check("character of rho is (4, 0, 1, -1, -1)", [chi_rho[c] for c in CLASSES] == [4, 0, 1, -1, -1])
    check("rho is irreducible: sum |chi|^2 = 60", sum(SIZES[c] * chi_rho[c] ** 2 for c in CLASSES) == 60)
    G = [[2 if i == j else 1 for j in range(4)] for i in range(4)]  # Gram of f_i = e_i - e_5
    check("G = I + J is rho-invariant", all(imatmul(transpose(R[p]), imatmul(G, R[p])) == G for p in perms))

    # E2 -------------------------------------------------------------------------------------------------------------
    print("E2  character table and End(4)")
    check("character table is orthonormal (exact in Q(sqrt5))",
          all(inner(CHI[x], CHI[y]).eq(ONE if x == y else ZERO) for x in LABELS for y in LABELS))
    check("chi_rho = chi_4", all(kint(chi_rho[c]).eq(CHI["4"][k]) for k, c in enumerate(CLASSES)))
    chi_end = [kint(chi_rho[c] ** 2) for c in CLASSES]
    mult_end = {x: inner(chi_end, CHI[x]) for x in LABELS}
    check("End(4) = 1 + 3 + 3' + 4 + 5, each once (multiplicity-free)", all(m.eq(ONE) for m in mult_end.values()))
    chi_l2 = [kint((chi_rho[c] ** 2 - chi_rho[SQUARE[c]]) // 2) for c in CLASSES]
    chi_s2 = [kint((chi_rho[c] ** 2 + chi_rho[SQUARE[c]]) // 2) for c in CLASSES]
    check("Lambda^2 4 has character (6,-2,0,1,1) = 3 + 3'",
          [int(x.a) for x in chi_l2] == [6, -2, 0, 1, 1] and all(
              inner(chi_l2, CHI[x]).eq(ONE if x in ("3", "3'") else ZERO) for x in LABELS))
    check("Sym^2 4 has character (10,2,1,0,0) = 1 + 4 + 5",
          [int(x.a) for x in chi_s2] == [10, 2, 1, 0, 0] and all(
              inner(chi_s2, CHI[x]).eq(ONE if x in ("1", "4", "5") else ZERO) for x in LABELS))

    # E3 -------------------------------------------------------------------------------------------------------------
    print("E3  isotypic projectors of End(4) over Q(sqrt5)")
    AD = {p: ad(p) for p in perms}
    csum = {c: [[0] * 16 for _ in range(16)] for c in CLASSES}
    for p, c in classes.items():
        A = AD[p]
        for i in range(16):
            for j in range(16):
                csum[c][i][j] += A[i][j]
    P = {}
    for x in LABELS:
        coeff = [CHI[x][k].scale(Q(DIMS[x], 60)) for k in range(5)]
        P[x] = [[sum((coeff[k].scale(Q(csum[c][i][j])) for k, c in enumerate(CLASSES) if csum[c][i][j]), ZERO)
                 for j in range(16)] for i in range(16)]
    keq = lambda A, B: all(a.eq(b) for ra, rb in zip(A, B) for a, b in zip(ra, rb))
    kzero = lambda A: all(not a.nz() for r in A for a in r)
    for x in LABELS:
        check(f"P_{x} idempotent", keq(kmatmul(P[x], P[x]), P[x]))
    check("P_x P_y = 0 for all x != y", all(kzero(kmatmul(P[x], P[y])) for x in LABELS for y in LABELS if x != y))
    total = [[sum((P[x][i][j] for x in LABELS), ZERO) for j in range(16)] for i in range(16)]
    check("sum of projectors = identity", keq(total, [[ONE if i == j else ZERO for j in range(16)] for i in range(16)]))
    gens = [five, (1, 2, 0, 3, 4)]
    seen, frontier = {tuple(range(5))}, [tuple(range(5))]
    while frontier:
        nxt = []
        for p in frontier:
            for s in gens:
                q = compose(s, p)
                if q not in seen:
                    seen.add(q)
                    nxt.append(q)
        frontier = nxt
    check("(1 2 3 4 5) and (1 2 3) generate A5", len(seen) == 60)
    kA = {s: [[kint(v) for v in r] for r in AD[s]] for s in gens}
    check("each projector commutes with Ad(A5) (on the two generators)",
          all(keq(kmatmul(kA[s], P[x]), kmatmul(P[x], kA[s])) for s in gens for x in LABELS))
    B = {}
    for x in LABELS:
        sp = Span()
        for j in range(16):
            sp.add(col(P[x], j))
        B[x] = sp.basis()
        check(f"rank P_{x} = {DIMS[x]}", sp.dim == DIMS[x])
    ident = vec([[ONE if i == j else ZERO for j in range(4)] for i in range(4)])
    check("component 1 = span(identity)", rank(B["1"] + [ident]) == 1)
    kG = [[kint(v) for v in r] for r in G]

    def g_sym(u):  # G X symmetric ?
        GX = kmatmul(kG, mat4(u))
        return all(GX[i][j].eq(GX[j][i]) for i in range(4) for j in range(4))

    def g_anti(u):  # G X antisymmetric ?
        GX = kmatmul(kG, mat4(u))
        return all((GX[i][j] + GX[j][i]).eq(ZERO) for i in range(4) for j in range(4))

    check("3 + 3' = so(4, G) (G-antisymmetric; dim 6 = dim so(4))", all(g_anti(u) for u in B["3"] + B["3'"]))
    check("1 + 4 + 5 = G-symmetric matrices (dim 10)", all(g_sym(u) for u in B["1"] + B["4"] + B["5"]))

    adapted = [v for x in LABELS for v in B[x]]
    A_cols = [[adapted[j][i] for j in range(16)] for i in range(16)]
    A_inv = kinverse(A_cols)
    offs, o = {}, 0
    for x in LABELS:
        offs[x] = (o, o + DIMS[x])
        o += DIMS[x]

    def coords(v):
        return [r[0] for r in kmatvec(A_inv, v)]

    def block(v, x):
        c = coords(v)
        return c[offs[x][0]: offs[x][1]]

    # E4 -------------------------------------------------------------------------------------------------------------
    print("E4  bracket table of gl(4) by A5 type: rank of [x, y] -> nu   (0 = that component vanishes identically)")
    table = {}
    for i, x in enumerate(LABELS):
        for y in LABELS[i:]:
            brs = [bracket(u, v) for a, u in enumerate(B[x]) for b, v in enumerate(B[y]) if x != y or a < b]
            row = {}
            for nu in LABELS:
                row[nu] = rank([block(w, nu) for w in brs]) if brs else 0
            table[(x, y)] = row
            print(f"      [{x:>2},{y:>2}] -> " + "  ".join(f"{nu}:{row[nu]}" for nu in LABELS))
    expect_nonzero = {  # what the exact computation must show
        ("3", "3"): {"3"}, ("3'", "3'"): {"3'"}, ("3", "3'"): set(),
        ("3'", "5"): {"4", "5"}, ("3", "5"): {"4", "5"}, ("3", "4"): {"4", "5"}, ("3'", "4"): {"4", "5"},
        ("4", "4"): {"3", "3'"}, ("4", "5"): {"3", "3'"}, ("5", "5"): {"3", "3'"},
    }
    for x in LABELS:
        for y in LABELS:
            if (x, y) in table and ("1" in (x, y)):
                check(f"[{x},{y}] = 0 (1 is central)", all(v == 0 for v in table[(x, y)].values()))
    for key, nz in expect_nonzero.items():
        got = {nu for nu, r in table[key].items() if r}
        check(f"[{key[0]},{key[1]}] has nonzero components exactly {sorted(nz) or 'none'}", got == nz)
    r35 = table[("3'", "5")]["4"]
    check(f"COLOUR: [3', 5] has a nonzero component on the geometry-typed 4 (rank {r35})", r35 > 0)
    check("COLOUR: [5, 5] has a nonzero component on the weak-typed 3", table[("5", "5")]["3"] > 0)

    # E5 -------------------------------------------------------------------------------------------------------------
    print("E5  direct Lie closure of all 32 A5-invariant subspaces (sums of isotypic components)")

    def closure(gens_):
        sp = Span()
        elems = []
        for g_ in gens_:
            if sp.add(g_):
                elems.append(sp.rows[-1][1])
        k = 0
        while k < len(elems):
            for j in range(k):
                if sp.add(bracket(elems[k], elems[j])):
                    elems.append(sp.rows[-1][1])
            k += 1
        return elems

    subalgebras, closures = [], {}
    for r_ in range(6):
        for S in itertools.combinations(LABELS, r_):
            gens_ = [v for x in S for v in B[x]]
            cl = closure(gens_)
            comps = tuple(x for x in LABELS if rank([block(v, x) for v in cl]) > 0) if cl else ()
            ok_sum = len(cl) == sum(DIMS[x] for x in comps)
            closures[S] = comps
            if not ok_sum:
                check(f"closure of {S} is a sum of isotypic components", False)
            if len(cl) == sum(DIMS[x] for x in S):
                subalgebras.append(S)
    name = lambda S: "+".join(S) if S else "0"
    print("      A5-invariant Lie subalgebras: " + ", ".join(name(S) for S in subalgebras))
    expected_sub = [(), ("1",), ("3",), ("3'",), ("1", "3"), ("1", "3'"), ("3", "3'"), ("1", "3", "3'"),
                    ("3", "3'", "4", "5"), ("1", "3", "3'", "4", "5")]
    check("exactly 10 A5-invariant subalgebras: 0, 1, 3, 3', 1+3, 1+3', 3+3', 1+3+3', sl(4), gl(4)",
          sorted(subalgebras) == sorted(expected_sub))
    check("no A5-invariant subalgebra of dimension 8 (so none of type su(3), su(2,1) or sl(3,R))",
          all(sum(DIMS[x] for x in S) != 8 for S in subalgebras))
    check("3' + 5 (registry colour) is not a subalgebra; its Lie closure is 3+3'+4+5 = sl(4) (dim 15)",
          ("3'", "5") not in subalgebras and closures[("3'", "5")] == ("3", "3'", "4", "5"))
    check("3 + 5 is not a subalgebra either; Lie closure sl(4)", closures[("3", "5")] == ("3", "3'", "4", "5"))
    check("1 + 3 + 3' + 5 (the registry's 12 gauge-typed generators): Lie closure is all of gl(4) (dim 16)",
          closures[("1", "3", "3'", "5")] == tuple(LABELS))
    check("1 + 3 (registry Y + W) is a subalgebra", ("1", "3") in subalgebras)

    # E6 -------------------------------------------------------------------------------------------------------------
    print("E6  trace form and Killing forms")
    Gram = [[ktrace_prod(u, v) for v in adapted] for u in adapted]
    blk = [x for x in LABELS for _ in range(DIMS[x])]
    check("distinct isotypic blocks are tr-orthogonal",
          all(not Gram[i][j].nz() for i in range(16) for j in range(16) if blk[i] != blk[j]))
    sig = {}
    for x in LABELS:
        a, b = offs[x]
        sig[x] = signature([r[a:b] for r in Gram[a:b]])
    check("tr(XY) negative definite on 3 and on 3', positive definite on 1, 4 and 5",
          sig["3"] == (0, 3) and sig["3'"] == (0, 3) and sig["1"] == (1, 0) and sig["4"] == (4, 0) and sig["5"] == (5, 0),
          str(sig))
    a3, b3 = offs["3'"]
    a5, b5 = offs["5"]
    idx = list(range(a3, b3)) + list(range(a5, b5))
    check("trace form on 3' + 5 has signature (5, 3): indefinite, so 3' + 5 cannot sit in a compact subalgebra",
          signature([[Gram[i][j] for j in idx] for i in idx]) == (5, 3))
    for x in ("3", "3'"):
        adm = []
        for u in B[x]:
            adm.append([[block(bracket(u, v), x)[r] for v in B[x]] for r in range(3)])
        kil = [[sum((kmatmul(adm[i], adm[j])[t][t] for t in range(3)), ZERO) for j in range(3)] for i in range(3)]
        check(f"Killing form of the subalgebra {x} is negative definite (it is su(2))", signature(kil) == (0, 3))

    # E7 -------------------------------------------------------------------------------------------------------------
    print("E7  the outer automorphism swaps 3 and 3'")
    tau = (1, 0, 2, 3, 4)
    check("tau = (1 2) normalises A5", all(compose(compose(tau, p), inverse(tau)) in classes for p in perms))
    adt = [[kint(v) for v in r] for r in kron(rho(tau), transpose(rho(inverse(tau))))]
    image = {x: [[r[0] for r in kmatvec(adt, v)] for v in B[x]] for x in LABELS}
    swap = {"1": "1", "3": "3'", "3'": "3", "4": "4", "5": "5"}
    check("Ad(tau) maps each isotypic component x onto component swap(x) (3 <-> 3')",
          all(rank(image[x] + B[swap[x]]) == DIMS[x] for x in LABELS))
    sym = True
    for (x, y), row in table.items():
        sx, sy = swap[x], swap[y]
        key = (sx, sy) if (sx, sy) in table else (sy, sx)
        sym &= all(row[nu] == table[key][swap[nu]] for nu in LABELS)
    check("bracket table symmetric under 3 <-> 3'", sym)

    # E8 -------------------------------------------------------------------------------------------------------------
    print("E8  sl(3) irreducible representations of small dimension (Weyl dimension formula)")
    small = {(m, n): (m + 1) * (n + 1) * (m + n + 2) // 2 for m in range(8) for n in range(8)
             if (m + 1) * (n + 1) * (m + n + 2) // 2 <= 4}
    check("irreps of dimension <= 4: only (0,0) [1], (1,0) [3], (0,1) [3bar]", small == {(0, 0): 1, (1, 0): 3, (0, 1): 3})
    check("dimension is increasing in m and n, so the search range is exhaustive",
          all((m + 2) * (n + 1) * (m + n + 3) > (m + 1) * (n + 1) * (m + n + 2) and
              (m + 1) * (n + 2) * (m + n + 3) > (m + 1) * (n + 1) * (m + n + 2) for m in range(8) for n in range(8)))
    reps4 = []
    irr = list(small)
    for k in range(1, 5):
        for combo in itertools.combinations_with_replacement(irr, k):
            if sum(small[c] for c in combo) == 4:
                reps4.append(tuple(sorted(combo)))
    selfconj = [r for r in reps4 if tuple(sorted((n, m) for m, n in r)) == r]
    check("4-dim representations: 4x1, 3+1, 3bar+1; the only self-conjugate one is 4 x trivial",
          sorted(reps4) == sorted([((0, 0),) * 4, ((0, 0), (1, 0)), ((0, 0), (0, 1))]) and selfconj == [((0, 0),) * 4])

    # E9 -------------------------------------------------------------------------------------------------------------
    print("E9  P4.2 set-up: equivariant antisymmetric brackets on V = 1 + 3 + 3' + 5")
    chiV = [CHI["1"][k] + CHI["3"][k] + CHI["3'"][k] + CHI["5"][k] for k in range(5)]
    chiL2V = [(chiV[k] * chiV[k] - chiV[CLASSES.index(SQUARE[c])]).scale(Q(1, 2)) for k, c in enumerate(CLASSES)]
    multL2V = {x: inner(chiL2V, CHI[x]) for x in LABELS}
    check("Lambda^2 V = 5x3 + 5x3' + 4x4 + 4x5 (no trivial summand)",
          [multL2V[x].eq(kint(n)) for x, n in zip(LABELS, [0, 5, 5, 4, 4])] == [True] * 5,
          ", ".join(f"{x}:{int(multL2V[x].a)}" for x in LABELS))
    check("dimension count: sum mult x dim = 66 = C(12, 2)",
          sum(int(multL2V[x].a) * DIMS[x] for x in LABELS) == 66 and all(multL2V[x].b == 0 for x in LABELS))
    homdim = sum(int(multL2V[x].a) for x in ("1", "3", "3'", "5"))
    check("dim Hom_A5(Lambda^2 V, V) = 14; no equivariant bracket has a component on 1", homdim == 14)

    # Native part ----------------------------------------------------------------------------------------------------
    print("N   the archived registry (charged_gauge_join_operators.npz, float64)")
    import numpy as np

    g = dict(np.load(REGISTRY, allow_pickle=False))
    arch_perms = [tuple(int(v) for v in p) for p in g["A5_permutations"]]
    check("archived A5_permutations = the same 60 permutations in the same order", arch_perms == perms)
    Q4 = g["A5_V4_basis"]
    F = np.array([[(1.0 if i == j else 0.0) - (1.0 if i == 4 else 0.0) for j in range(4)] for i in range(5)])
    T = Q4.T @ F
    Ti = np.linalg.inv(T)
    res1 = max(np.abs(g["A5_V4"][k] - T @ np.array(R[p], dtype=float) @ Ti).max() for k, p in enumerate(perms))
    check("N1 archived A5_V4 = T rho T^-1 (the hidden quartet is this representation)", res1 < 1e-12, f"{res1:.1e}")
    AdT = np.kron(T, Ti.T)
    AdTi = np.linalg.inv(AdT)
    fl = lambda M: np.array([[x.to_float() for x in r] for r in M])
    res2 = max(np.abs(g["A5_End4_projectors"][j] - AdT @ fl(P[x]) @ AdTi).max() for j, x in enumerate(LABELS))
    check("N2 archived End(4) projectors [1,3,3',4,5] = exact projectors transported by T", res2 < 1e-11, f"{res2:.1e}")
    Bg, Bgeo, f = g["A5_gauge_response_basis"], g["A5_geometry_response_basis"], g["SU3_structure_constants"]
    M = [Bg[:, c].reshape(4, 4) for c in range(12)]
    com = lambda X, Y: X @ Y - Y @ X
    Yres = max(np.abs(com(M[0], X)).max() for X in M)
    check("N3 registry Y = I/2 is central", np.allclose(M[0], np.eye(4) / 2) and Yres < 1e-14)
    Wb = Bg[:, 1:4]
    wres = max(np.linalg.norm(com(M[i], M[j]).reshape(-1) - Wb @ (Wb.T @ com(M[i], M[j]).reshape(-1)))
               for i in range(1, 4) for j in range(1, 4))
    check("N3 registry W1..W3 close on their own span (su(2))", wres < 1e-12, f"{wres:.1e}")
    geo = [np.linalg.norm(Bgeo.T @ com(M[4 + a], M[4 + b]).reshape(-1)) for a in range(8) for b in range(8)]
    lhs = np.concatenate([com(M[4 + a], M[4 + b]).reshape(-1) for a in range(8) for b in range(8)])
    rhs = np.concatenate([sum(f[a, b, c] * Bg[:, 4 + c] for c in range(8)) for a in range(8) for b in range(8)])
    lam = float(lhs @ rhs / (rhs @ rhs))
    rel = float(np.linalg.norm(lhs - lam * rhs) / np.linalg.norm(lhs))
    check("N3 registry colour C1..C8: max |4_g component of [C_a, C_b]| is far from 0", max(geo) > 0.1,
          f"max {max(geo):.4f}, pairs with nonzero 4_g part {sum(1 for x in geo if x > 1e-9)}/64")
    check("N3 best real multiple of the archived su(3) bracket misses [C_a, C_b] (relative residual > 0.5)",
          rel > 0.5, f"lambda {lam:.4f}, relative residual {rel:.4f}")

    print(f"time {time.time() - t0:.1f} s")
    if FAILED:
        print(f"FAILED: {len(FAILED)} check(s): " + "; ".join(FAILED))
        return 1
    print("RESULT (executed): in End(4) = gl(4,R) of the hidden quartet, the A5-invariant Lie subalgebras are exactly "
          "0, 1, 3, 3', 1+3, 1+3', 3+3', 1+3+3', sl(4), gl(4). The colour-typed 3'+5 is not closed ([3',5] has a "
          "nonzero 4_g component); its Lie closure is sl(4,R). The 12 gauge-typed generators generate all of gl(4,R).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
