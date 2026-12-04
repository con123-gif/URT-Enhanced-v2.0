#!/usr/bin/env python3
"""Red-team review certificate for s4.gl4_colour_closure (P4.1). Exits non-zero on any failure.

This is an independent re-derivation, written from the s4 statement alone, before the s4 proof or certificate was read.
It differs from the s4 certificate in software, basis and construction:
  * software: sympy's algebraic field QQ<sqrt5> with a hand-written Gauss elimination (s4 used python-flint, with a
    stdlib-fractions fallback); sympy's exact charpoly over QQ; numpy only for the archived float registry;
  * basis: the simple-root basis f_i = e_i - e_{i+1} of the sum-zero hyperplane of Q^5 (Gram matrix = the A4 Cartan
    matrix, det 5), not the I + J basis;
  * construction: the isotypic components of End(4) are the eigenspaces of ONE class-sum operator
    Z = sum_{g in 5A} Ad rho(g) (eigenvalue |5A| chi(g)/chi(1) on the chi-isotypic part), not character projectors;
    and the 3 / 3' split is rebuilt a second time with no A5 at all, as the self-dual / anti-self-dual ideals of so(G)
    (Hodge star of the invariant metric G).
"""
import itertools
import sys
import time
from fractions import Fraction
from pathlib import Path

import sympy as sp
from sympy import QQ, sqrt

T0 = time.time()
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NPZ = ROOT / "research_archive/2026-10-17_original_oct08_source/combined_source_work/gauge/charged_gauge_join_operators.npz"

K = QQ.algebraic_field(sqrt(5))
ONE, ZERO = K.one, K.zero
SQ5 = K.from_sympy(sqrt(5))
PHI = (ONE + SQ5) * K.from_sympy(sp.Rational(1, 2))
FAILS, N = [], [0]


def check(name, ok, detail=""):
    N[0] += 1
    print(("PASS " if ok else "FAIL ") + name + (f"   [{detail}]" if detail else ""))
    if not ok:
        FAILS.append(name)


def kq(x):
    x = Fraction(x)
    return K.from_sympy(sp.Rational(x.numerator, x.denominator))


def ab(d):
    """d = a + b*sqrt5 with a, b rational (exact)."""
    e = sp.expand(K.to_sympy(d))
    b = e.coeff(sp.sqrt(5))
    a = sp.expand(e - b * sp.sqrt(5))
    assert a.is_Rational and b.is_Rational, e
    return Fraction(int(a.p), int(a.q)), Fraction(int(b.p), int(b.q))


def sgn(d):
    a, b = ab(d)
    if b == 0:
        return (a > 0) - (a < 0)
    if a == 0:
        return (b > 0) - (b < 0)
    if (a > 0) == (b > 0):
        return 1 if a > 0 else -1
    big = a * a > 5 * b * b  # a^2 = 5 b^2 is impossible for rationals unless both vanish
    return (1 if a > 0 else -1) if big else (1 if b > 0 else -1)


# ----------------------------------------------------------------------------- exact linear algebra over K
def rref(rows, ncols):
    M = [list(r) for r in rows]
    piv, r = [], 0
    for c in range(ncols):
        p = next((i for i in range(r, len(M)) if M[i][c] != ZERO), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        inv = ONE / M[r][c]
        M[r] = [x * inv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != ZERO:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == len(M):
            break
    return M[:r], piv


def rank(rows, ncols=16):
    return len(rref(rows, ncols)[0]) if rows else 0


def nullspace(rows, ncols):
    R, piv = rref(rows, ncols)
    out = []
    for f in (c for c in range(ncols) if c not in piv):
        v = [ZERO] * ncols
        v[f] = ONE
        for i, pc in enumerate(piv):
            v[pc] = -R[i][f]
        out.append(v)
    return out


def inverse(M):
    n = len(M)
    aug = [list(M[i]) + [ONE if i == j else ZERO for j in range(n)] for i in range(n)]
    R, piv = rref(aug, 2 * n)
    assert piv == list(range(n)), "singular"
    return [row[n:] for row in R]


def matvec(M, v):
    return [sum((a * b for a, b in zip(row, v)), ZERO) for row in M]


def mm(A, B):
    return [[sum((A[i][t] * B[t][j] for t in range(len(B))), ZERO) for j in range(len(B[0]))] for i in range(len(A))]


def tp(A):
    return [list(r) for r in zip(*A)]


def br(X, Y):
    P, Q = mm(X, Y), mm(Y, X)
    return [[P[i][j] - Q[i][j] for j in range(4)] for i in range(4)]


def vec(X):
    return [X[i][j] for i in range(4) for j in range(4)]


def mat(v):
    return [list(v[4 * i:4 * i + 4]) for i in range(4)]


def tr(X):
    return sum((X[i][i] for i in range(4)), ZERO)


def signature(M):
    A = [list(r) for r in M]
    n, pos, neg = len(A), 0, 0
    idx = list(range(n))
    while idx:
        i = next((i for i in idx if A[i][i] != ZERO), None)
        if i is None:
            pair = next(((i, j) for i in idx for j in idx if i != j and A[i][j] != ZERO), None)
            if pair is None:
                break
            i, j = pair
            A[i] = [x + y for x, y in zip(A[i], A[j])]
            for t in range(n):
                A[t][i] = A[t][i] + A[t][j]
        d = A[i][i]
        s = sgn(d)
        pos, neg = pos + (s > 0), neg + (s < 0)
        idx.remove(i)
        for r in idx:
            if A[r][i] != ZERO:
                f = A[r][i] / d
                A[r] = [x - f * y for x, y in zip(A[r], A[i])]
                for t in range(n):
                    A[t][r] = A[t][r] - f * A[t][i]
    return pos, neg, n - pos - neg


# ----------------------------------------------------------------------------- R1: the representation (integers)
A5 = [p for p in itertools.permutations(range(5))
      if sum(p[i] > p[j] for i in range(5) for j in range(i + 1, 5)) % 2 == 0]


def comp(p, q):
    return tuple(p[q[i]] for i in range(5))


def pinv(p):
    return tuple(p.index(i) for i in range(5))


def diff_coords(a, b):  # e_a - e_b in the basis f_t = e_t - e_{t+1}
    v = [0] * 4
    for t in range(min(a, b), max(a, b)):
        v[t] += 1 if a < b else -1
    return v


def rho_int(p):  # P e_j = e_{p[j]}, so P f_i = e_{p[i]} - e_{p[i+1]}
    cols = [diff_coords(p[i], p[i + 1]) for i in range(4)]
    return [[cols[j][i] for j in range(4)] for i in range(4)]


def imm(A, B):
    return [[sum(A[i][t] * B[t][j] for t in range(4)) for j in range(4)] for i in range(4)]


RHO = {p: rho_int(p) for p in A5}
check("R1.homomorphism: rho(pq) = rho(p) rho(q) for all 3600 pairs (integer matrices)",
      all(imm(RHO[p], RHO[q]) == RHO[comp(p, q)] for p in A5 for q in A5))
G = [[2 if i == j else (-1 if abs(i - j) == 1 else 0) for j in range(4)] for i in range(4)]
check("R1.invariant form: rho(g)^T G rho(g) = G, G = A4 Cartan matrix (det 5)",
      all(imm(imm([list(r) for r in zip(*RHO[p])], G), RHO[p]) == G for p in A5)
      and sp.Matrix(G).det() == 5)

C0 = (1, 2, 3, 4, 0)  # the 5-cycle (0 1 2 3 4): the archive's `five`, so class 5A is the archive's class 5
C5A = {comp(comp(g, C0), pinv(g)) for g in A5}


def cls(p):
    if p == tuple(range(5)):
        return "1A"
    o, x = 1, p
    while x != tuple(range(5)):
        x, o = comp(p, x), o + 1
    return {2: "2A", 3: "3A"}.get(o, "5A" if p in C5A else "5B")


CLASSES = {c: [p for p in A5 if cls(p) == c] for c in ("1A", "2A", "3A", "5A", "5B")}
chi4 = {c: sum(RHO[ps[0]][i][i] for i in range(4)) for c, ps in CLASSES.items()}
sizes = {c: len(ps) for c, ps in CLASSES.items()}
check("R1.class sizes 1,15,20,12,12", [sizes[c] for c in ("1A", "2A", "3A", "5A", "5B")] == [1, 15, 20, 12, 12])
check("R1.character (4,0,1,-1,-1) and <chi,chi> = 1: rho is absolutely irreducible",
      [chi4[c] for c in ("1A", "2A", "3A", "5A", "5B")] == [4, 0, 1, -1, -1]
      and Fraction(sum(sizes[c] * chi4[c] ** 2 for c in sizes), 60) == 1)

# ----------------------------------------------------------------------------- R2: class-sum operator on End(4)
Z = [[0] * 16 for _ in range(16)]
for p in CLASSES["5A"]:
    R, Ri = RHO[p], RHO[pinv(p)]
    for i, j, a, b in itertools.product(range(4), repeat=4):
        Z[4 * i + j][4 * a + b] += R[i][a] * Ri[b][j]
x = sp.Symbol("x")
cp = sp.Matrix(Z).charpoly(x).as_expr()
target = sp.expand((x - 12) * (x ** 2 - 4 * x - 16) ** 3 * (x + 3) ** 4 * x ** 5)
check("R2.charpoly(Z) = (x-12)(x^2-4x-16)^3 (x+3)^4 x^5 exactly (sympy, over QQ)", sp.expand(cp - target) == 0)
ZK = [[kq(z) for z in row] for row in Z]
EIG = {"1": kq(12), "3": 4 * PHI, "3'": 4 * (ONE - PHI), "4": kq(-3), "5": kq(0)}  # |5A| chi(5A)/chi(1)
LABELS = ["1", "3", "3'", "4", "5"]
DIM = {"1": 1, "3": 3, "3'": 3, "4": 4, "5": 5}
E = {}
for lab in LABELS:
    M = [[ZK[i][j] - (EIG[lab] if i == j else ZERO) for j in range(16)] for i in range(16)]
    E[lab] = nullspace(M, 16)
check("R2.eigenspace dimensions 1,3,3,4,5 (multiplicity-free; total 16)",
      [len(E[l]) for l in LABELS] == [1, 3, 3, 4, 5], str([len(E[l]) for l in LABELS]))
ALLV = [v for l in LABELS for v in E[l]]
check("R2.End(4) = 1 + 3 + 3' + 4 + 5 as a direct sum (the 16 eigenvectors have rank 16)", rank(ALLV) == 16)
B = [list(col) for col in zip(*ALLV)]  # columns = adapted basis
BI = inverse(B)
BLK, o = {}, 0
for l in LABELS:
    BLK[l] = list(range(o, o + DIM[l]))
    o += DIM[l]
CHAR = {"1": [1, 1, 1, 1, 1], "3": [3, -1, 0, PHI, ONE - PHI], "3'": [3, -1, 0, ONE - PHI, PHI],
        "4": [4, 0, 1, -1, -1], "5": [5, 1, -1, 0, 0]}
ok_char, ok_inv = True, True
for ci, c in enumerate(("1A", "2A", "3A", "5A", "5B")):
    p = CLASSES[c][0]
    R, Ri = RHO[p], RHO[pinv(p)]
    Ad = [[kq(R[i][a] * Ri[b][j]) for a in range(4) for b in range(4)] for i in range(4) for j in range(4)]
    Mg = mm(BI, mm(Ad, B))
    for l in LABELS:
        t = sum((Mg[k][k] for k in BLK[l]), ZERO)
        want = CHAR[l][ci] if not isinstance(CHAR[l][ci], int) else kq(CHAR[l][ci])
        ok_char &= (t == want)
        ok_inv &= all(Mg[r][k] == ZERO for k in BLK[l] for r in range(16) if r not in BLK[l])
check("R2.each eigenspace is A5-invariant (class representatives)", ok_inv)
check("R2.characters on the eigenspaces = A5 table; the archive's labels: 3 has chi(5A)=phi, 3' has 1-phi", ok_char)

# ----------------------------------------------------------------------------- R3: metric types and the 1
GK = [[kq(g) for g in row] for row in G]
def is_Ganti(X): return all(v == ZERO for v in vec([[a + b for a, b in zip(r1, r2)] for r1, r2 in zip(mm(tp(X), GK), mm(GK, X))]))
def is_Gsym(X): return all(v == ZERO for v in vec([[a - b for a, b in zip(r1, r2)] for r1, r2 in zip(mm(tp(X), GK), mm(GK, X))]))
check("R3.3 and 3' are G-antisymmetric: 3 + 3' = so(G) (dims 3+3 = 6)",
      all(is_Ganti(mat(v)) for l in ("3", "3'") for v in E[l]))
check("R3.1, 4, 5 are G-symmetric: 1 + 4 + 5 = Sym_G (dims 1+4+5 = 10)",
      all(is_Gsym(mat(v)) for l in ("1", "4", "5") for v in E[l]))
Iv = vec([[ONE if i == j else ZERO for j in range(4)] for i in range(4)])
check("R3.the 1 is R*I", rank(E["1"] + [Iv]) == 1)

# ----------------------------------------------------------------------------- R4: A5-free rebuild of 3 / 3'
GI = [[kq(Fraction(int(n.p), int(n.q))) for n in row] for row in sp.Matrix(G).inv().tolist()]
def eps(*ix):
    if len(set(ix)) < 4:
        return 0
    return (-1) ** sum(ix[a] > ix[b] for a in range(4) for b in range(a + 1, 4))
EPS = {ix: eps(*ix) for ix in itertools.product(range(4), repeat=4)}
def hodge_S(X):  # X in so(G) -> G^{-1} * star(G X); star w.r.t. G, sqrt(det G) = sqrt5
    w = mm(GK, X)
    wu = mm(mm(GI, w), GI)  # raise both indices
    s = [[sum((kq(EPS[(i, j, k, l)]) * wu[k][l] for k in range(4) for l in range(4) if EPS[(i, j, k, l)]), ZERO)
          * SQ5 * kq(Fraction(1, 2)) for j in range(4)] for i in range(4)]
    return mm(GI, s)
# row (i,j), column (a,b) of the system (X^T G + G X)_{ij} = sum_a X_{a i} G_{a j} + sum_b G_{i b} X_{b j} = 0
SOG = nullspace([[(kq(G[a][j]) if b == i else ZERO) + (kq(G[i][a]) if b == j else ZERO)
                  for a in range(4) for b in range(4)] for i in range(4) for j in range(4)], 16)
ok_dim = len(SOG) == 6 and all(is_Ganti(mat(v)) for v in SOG)
Sv = [vec(hodge_S(mat(v))) for v in SOG]
ok_sq = all(vec(hodge_S(mat(s))) == v for s, v in zip(Sv, SOG))
plus = [[a + b for a, b in zip(v, s)] for v, s in zip(SOG, Sv)]
minus = [[a - b for a, b in zip(v, s)] for v, s in zip(SOG, Sv)]
check("R4.so(G) is 6-dim; S = G^-1 * star * G maps so(G) to itself with S^2 = 1", ok_dim and ok_sq)
check("R4.the +1 and -1 eigenspaces of S are 3-dim each", rank(plus) == 3 and rank(minus) == 3)
def ideal(U):
    return rank(U + [vec(br(mat(u), mat(v))) for u in U for v in SOG]) == rank(U)
check("R4.both are Lie ideals of so(G) (A5 not used)", ideal(rref(plus, 16)[0]) and ideal(rref(minus, 16)[0]))
match = sorted((rank(E[l] + U) == 3, l, nm) for l in ("3", "3'") for nm, U in (("+", plus), ("-", minus)))
check("R4.the two Hodge ideals are exactly the class-sum eigenspaces 3 and 3' (one each)",
      {(l, nm) for ok, l, nm in match if ok} in ({("3", "+"), ("3'", "-")}, {("3", "-"), ("3'", "+")}),
      ", ".join(f"{l}~{nm}" for ok, l, nm in match if ok))

# ----------------------------------------------------------------------------- R5: bracket table
CO = {}
for i in range(16):
    for j in range(16):
        CO[i, j] = matvec(BI, vec(br(mat([B[r][i] for r in range(16)]), mat([B[r][j] for r in range(16)]))))
def rk(mu, lam, nu):
    rows = [[CO[i, j][k] for k in BLK[nu]] for i in BLK[mu] for j in BLK[lam]]
    return rank(rows, len(BLK[nu]))
TABLE = {(mu, lam): tuple(rk(mu, lam, nu) for nu in LABELS)
         for a, mu in enumerate(LABELS) for lam in LABELS[a:]}
CLAIM = {}
for lam in LABELS:
    CLAIM["1", lam] = (0, 0, 0, 0, 0)
CLAIM["3", "3"], CLAIM["3'", "3'"], CLAIM["3", "3'"] = (0, 3, 0, 0, 0), (0, 0, 3, 0, 0), (0, 0, 0, 0, 0)
for pr in (("3", "4"), ("3", "5"), ("3'", "4"), ("3'", "5")):
    CLAIM[pr] = (0, 0, 0, 4, 5)
for pr in (("4", "4"), ("4", "5"), ("5", "5")):
    CLAIM[pr] = (0, 3, 3, 0, 0)
for key in TABLE:
    print(f"      [{key[0]},{key[1]}] -> ranks on (1,3,3',4,5) = {TABLE[key]}")
check("R5.the exact bracket table equals the s4 table entry by entry (15 unordered pairs x 5 targets)",
      TABLE == CLAIM)

# ----------------------------------------------------------------------------- R6: the 32 invariant subspaces
closed = []
for r in range(6):
    for S in itertools.combinations(LABELS, r):
        idx = [k for l in S for k in BLK[l]]
        out = [k for k in range(16) if k not in idx]
        if all(CO[i, j][k] == ZERO for i in idx for j in idx for k in out):
            closed.append(S)
CLAIMED_SUB = {(), ("1",), ("3",), ("3'",), ("1", "3"), ("1", "3'"), ("3", "3'"), ("1", "3", "3'"),
               ("3", "3'", "4", "5"), ("1", "3", "3'", "4", "5")}
check("R6.exactly ten of the 32 sums of isotypic components are Lie subalgebras, the s4 list",
      len(closed) == 10 and set(closed) == CLAIMED_SUB, str(len(closed)))
check("R6.none has dimension 8", all(sum(DIM[l] for l in S) != 8 for S in closed))
def invariants(S):
    idx = [k for l in S for k in BLK[l]]
    n = len(idx)
    if n == 0:
        return (0, 0, 0, (0, 0, 0))
    ad = {i: [[CO[i, j][k] for j in idx] for k in idx] for i in idx}  # ad_i on the subalgebra, coords idx
    kil = [[sum((sum((ad[i][a][b] * ad[j][b][a] for b in range(n)), ZERO) for a in range(n)), ZERO)
            for j in idx] for i in idx]
    centre = len(nullspace([[CO[i, j][k] for i in idx] for j in idx for k in idx], n))
    derived = rank([[CO[i, j][k] for k in idx] for i in idx for j in idx], n)
    return (n, centre, derived, signature(kil))
INV = {S: invariants(S) for S in closed}
for S in closed:
    print(f"      {'+'.join(S) or '0':>12}: dim, centre, derived, Killing signature (+,-,0) = {INV[S]}")
EXPECT = {(): (0, 0, 0, (0, 0, 0)), ("1",): (1, 1, 0, (0, 0, 1)), ("3",): (3, 0, 3, (0, 3, 0)),
          ("3'",): (3, 0, 3, (0, 3, 0)), ("1", "3"): (4, 1, 3, (0, 3, 1)), ("1", "3'"): (4, 1, 3, (0, 3, 1)),
          ("3", "3'"): (6, 0, 6, (0, 6, 0)), ("1", "3", "3'"): (7, 1, 6, (0, 6, 1)),
          ("3", "3'", "4", "5"): (15, 0, 15, (9, 6, 0)), ("1", "3", "3'", "4", "5"): (16, 1, 15, (9, 6, 1))}
check("R6.invariants fit the s4 types: R, su(2) x2, R+su(2) x2, so(4) (compact ss, dim 6), R+so(4), sl(4,R) "
      "(simple, Killing (9,6)), gl(4,R)", INV == EXPECT)
check("R6.sl(4,R) = 3+3'+4+5 is exactly the traceless matrices",
      all(tr(mat(v)) == ZERO for l in ("3", "3'", "4", "5") for v in E[l]))

# ----------------------------------------------------------------------------- R7: Lie closures
def closure(vs):
    cur = rref(vs, 16)[0]
    while True:
        new = rref(cur + [vec(br(mat(u), mat(v))) for u, v in itertools.combinations(cur, 2)], 16)[0]
        if len(new) == len(cur):
            return cur
        cur = new
c35 = closure(E["3'"] + E["5"])
check("R7.Lie closure of 3'+5 has dim 15 and is traceless: = sl(4,R)",
      len(c35) == 15 and all(tr(mat(v)) == ZERO for v in c35))
c12 = closure(E["1"] + E["3"] + E["3'"] + E["5"])
check("R7.Lie closure of the registry's twelve 1+3+3'+5 is all of gl(4,R) (dim 16)", len(c12) == 16)

# ----------------------------------------------------------------------------- R8: trace form
TF = {l: [[tr(mm(mat(u), mat(v))) for v in E[l]] for u in E[l]] for l in LABELS}
sig = {l: signature(TF[l]) for l in LABELS}
check("R8.tr(XY) negative definite on 3 and 3', positive definite on 1, 4, 5",
      sig == {"1": (1, 0, 0), "3": (0, 3, 0), "3'": (0, 3, 0), "4": (4, 0, 0), "5": (5, 0, 0)}, str(sig))
check("R8.distinct types are tr-orthogonal",
      all(tr(mm(mat(u), mat(v))) == ZERO for a, l in enumerate(LABELS) for m in LABELS[a + 1:]
          for u in E[l] for v in E[m]))
check("R8.signature of tr on 3'+5 is (5,3,0)",
      signature([[tr(mm(mat(u), mat(v))) for v in E["3'"] + E["5"]] for u in E["3'"] + E["5"]]) == (5, 3, 0))

# ----------------------------------------------------------------------------- R9: the outer automorphism
def rho_any(p):
    cols = [diff_coords(p[i], p[i + 1]) for i in range(4)]
    return [[kq(cols[j][i]) for j in range(4)] for i in range(4)]
ok9 = True
for a, b in itertools.combinations(range(5), 2):
    t = list(range(5))
    t[a], t[b] = b, a
    t = tuple(t)
    Rt, Rti = rho_any(t), rho_any(t)  # a transposition is an involution
    norm_ok = all(comp(comp(t, p), t) in RHO for p in A5)
    img = {l: [vec(mm(mm(Rt, mat(v)), Rti)) for v in E[l]] for l in LABELS}
    ok9 &= norm_ok and rank(img["3"] + E["3'"]) == 3 and rank(img["3'"] + E["3"]) == 3 \
        and all(rank(img[l] + E[l]) == DIM[l] for l in ("1", "4", "5"))
check("R9.every transposition tau (odd) normalises rho(A5); Ad(tau) swaps 3 <-> 3' and fixes 1, 4, 5", ok9)
SW = {"1": "1", "3": "3'", "3'": "3", "4": "4", "5": "5"}
def tkey(m, l): return tuple(sorted((m, l), key=LABELS.index))
def tswap(t): return (t[0], t[2], t[1], t[3], t[4])
check("R9.the bracket table is symmetric under 3 <-> 3' (every entry, targets swapped too)",
      all(TABLE[tkey(SW[m], SW[l])] == tswap(TABLE[m, l]) for (m, l) in TABLE))

# ----------------------------------------------------------------------------- R10: Theorem B input
small = [(a, b) for a in range(6) for b in range(6) if (a + 1) * (b + 1) * (a + b + 2) // 2 <= 4]
check("R10.Weyl: the sl(3,C) irreps of dim <= 4 are exactly V(0,0), V(1,0), V(0,1) (dims 1, 3, 3)",
      sorted(small) == [(0, 0), (0, 1), (1, 0)])

# ----------------------------------------------------------------------------- R12: the 14 that P4.2 builds on
# V = 1+3+3'+5 realised concretely inside End(4) (the adapted blocks); chi_V from the actual matrices, then
# chi_{Lambda^2 V}(g) = (chi_V(g)^2 - chi_V(g^2))/2 and the multiplicities by the inner product with the table.
VIDX = [k for l in ("1", "3", "3'", "5") for k in BLK[l]]
def chiV(p):
    R, Ri = RHO[p], RHO[pinv(p)]
    Ad = [[kq(R[i][a] * Ri[b][j]) for a in range(4) for b in range(4)] for i in range(4) for j in range(4)]
    Mg = mm(BI, mm(Ad, B))
    return sum((Mg[k][k] for k in VIDX), ZERO)
CLS = ("1A", "2A", "3A", "5A", "5B")
chiL2 = [(chiV(CLASSES[c][0]) ** 2 - chiV(comp(CLASSES[c][0], CLASSES[c][0]))) * kq(Fraction(1, 2)) for c in CLS]
def mult(lab):
    tot = sum((kq(sizes[c]) * chiL2[i] * (CHAR[lab][i] if not isinstance(CHAR[lab][i], int) else kq(CHAR[lab][i]))
               for i, c in enumerate(CLS)), ZERO)
    return tot * kq(Fraction(1, 60))
ML2 = {l: mult(l) for l in LABELS}
check("R12.Lambda^2 V = 5*3 + 5*3' + 4*4 + 4*5 (no 1), so dim Hom_A5(Lambda^2 V, V) = 0+5+5+4 = 14",
      [ML2[l] for l in LABELS] == [kq(0), kq(5), kq(5), kq(4), kq(4)]
      and sum((ML2[l] for l in ("1", "3", "3'", "5")), ZERO) == kq(14), str([K.to_sympy(ML2[l]) for l in LABELS]))

# ----------------------------------------------------------------------------- R11: native float registry
import numpy as np
d = np.load(NPZ)
perms = [tuple(int(v) for v in p) for p in d["A5_permutations"]]
check("R11.archived A5_permutations = the 60 even permutations", sorted(perms) == sorted(A5))
Q4, D4 = d["A5_V4_basis"], d["A5_V4"]
F = np.array([[1.0 if i == t else (-1.0 if i == t + 1 else 0.0) for t in range(4)] for i in range(5)])
Tm = Q4.T @ F  # archived coordinates of my basis vectors
Rf = {p: np.array(RHO[p], float) for p in A5}
n1 = max(np.abs(D4[k] @ Tm - Tm @ Rf[p]).max() for k, p in enumerate(perms))
check("R11.N1: archived A5_V4 = Tm rho Tm^-1 with Tm = Q4^T F (max entry error)", n1 < 1e-12, f"{n1:.1e}")
Tinv = np.linalg.inv(Tm)
def to_arch(v):
    X = np.array([[complex(K.to_sympy(v[4 * i + j])).real for j in range(4)] for i in range(4)])
    return (Tm @ X @ Tinv).reshape(-1)
Pa = d["A5_End4_projectors"]
lab_err = max(np.abs(Pa[jn] @ to_arch(v) - (to_arch(v) if ln == lm else 0)).max()
              for jn, ln in enumerate(LABELS) for lm in LABELS for v in E[lm])
check("R11.the archived End(4) projectors are my eigenspaces, label for label (weak = 3, colour 3' = 1-phi)",
      lab_err < 1e-10, f"{lab_err:.1e}")
gb, geo = d["A5_gauge_response_basis"], d["A5_geometry_response_basis"]
Cs = [gb[:, 4 + a].reshape(4, 4) for a in range(8)]
Ws = [gb[:, 1 + a].reshape(4, 4) for a in range(3)]
Yv = gb[:, 0].reshape(4, 4)
geo_norm = {}
for a, b in itertools.combinations(range(8), 2):
    c = Cs[a] @ Cs[b] - Cs[b] @ Cs[a]
    geo_norm[a, b] = float(np.linalg.norm(geo.T @ c.reshape(-1)))
nz = [k for k, v in geo_norm.items() if v > 1e-9]
mx = max(geo_norm.values())
check("R11.N2: 15 of the 28 colour pairs have a nonzero 4_g component; largest norm 0.8807",
      len(nz) == 15 and abs(mx - 0.8807) < 5e-5, f"{len(nz)} pairs, max {mx:.6f}")
ctype = {}
for a in range(8):
    v = Cs[a].reshape(-1)
    n3, n5 = np.linalg.norm(Pa[2] @ v), np.linalg.norm(Pa[4] @ v)
    ctype[a] = "3'" if n5 < 1e-12 and abs(n3 - np.linalg.norm(v)) < 1e-12 else (
        "5" if n3 < 1e-12 and abs(n5 - np.linalg.norm(v)) < 1e-12 else "mixed")
mixed = {(a, b) for a, b in itertools.combinations(range(8), 2) if {ctype[a], ctype[b]} == {"3'", "5"}}
check("R11.each archived colour matrix lies in 3' (3 of them) or in 5 (5 of them); the 15 nonzero pairs are exactly "
      "the 3 x 5 mixed pairs", sorted(ctype.values()).count("3'") == 3 and sorted(ctype.values()).count("5") == 5
      and set(nz) == mixed)
f = d["SU3_structure_constants"]
Rr = np.array([Cs[a] @ Cs[b] - Cs[b] @ Cs[a] for a in range(8) for b in range(8)])
Sr = np.array([sum(f[a, b, c] * Cs[c] for c in range(8)) for a in range(8) for b in range(8)])
lam = float((Rr * Sr).sum() / (Sr * Sr).sum())
res = float(np.linalg.norm(Rr - lam * Sr) / np.linalg.norm(Rr))
check("R11.N3: best real multiple of the archived su(3) structure constants leaves relative residual 0.9974",
      abs(res - 0.9974) < 5e-5, f"lambda = {lam:.6f}, residual = {res:.6f}")
Wspan = np.array([w.reshape(-1) for w in Ws]).T
wres = max(np.linalg.norm((np.eye(16) - Wspan @ np.linalg.pinv(Wspan)) @ (Ws[i] @ Ws[j] - Ws[j] @ Ws[i]).reshape(-1))
           for i in range(3) for j in range(3))
check("R11.weak triplet closes on its own span; Y = I/2 central",
      wres < 1e-12 and np.abs(Yv - np.eye(4) / 2).max() < 1e-12, f"{wres:.1e}")

print(f"\n{N[0] - len(FAILS)}/{N[0]} checks passed in {time.time() - T0:.1f} s")
if FAILS:
    print("FAILED: " + "; ".join(FAILS))
    sys.exit(1)
print("REVIEW CERTIFICATE PASS: the s4 Theorem A (items 1-6), the Theorem B input and the native N1-N3 numbers were "
      "re-derived independently (sympy QQ<sqrt5>, simple-root basis, class-sum eigenspaces, Hodge-star ideals).")
