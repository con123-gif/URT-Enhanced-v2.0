#!/usr/bin/env python3
"""Red-team review certificate: s4.centraliser_w_colour_3form (P4.3).

Independent route. No s4 code is imported or run, and no engine operator is used. Everything is exact:
integers, Z[phi], Q(sqrt5) as pairs (A, B) = A + sqrt5*B of flint fmpq matrices, ranks by realification over Q.

  A. Face space, own construction. Own icosahedron in Z[phi]; A5 = [I_h, I_h] on the 20 faces; own isotypic
     projectors (characters by element order and 5-cycle rotation angle); own W = sum of the 12 oriented vertex
     pentagrams. Own su(3): so(3)_rot on K = O7:3' + E9:5 is transported from R^3 + Sym^2_0 through the Galois-
     conjugate face-normal coordinates u, and g3' := so(3)_rot + (the unique spin-2 component of so(K)).
     f1 = so(iota3); f3, f4 := the 3- and 3'-isotypic parts of u(4)_J (A5 acting by conjugation).
     Theorem 1, Theorem 2 (structural count, every input executed), Theorem 3 (general bound + the 4-row table,
     centralisers and double centralisers computed in S = so(iota3) + so(E9 + O7) directly).
  B. Theorem 4 in a rational model of K: V = R^3 + Sym^2_0(R^3) with the standard so(3). Stabilisers of
     c_vol + t c_omega computed from the FULL 25-dim complement of so(3)_rot (no weight-space reduction):
     d(t) = det(C^T M(t)^T M(t) C) in Q[t], exact interpolation, flint factorisation, real roots.
     The A5-invariant 3-forms on K counted by the exact character formula.

Exits non-zero on the first failure. Prints what it proved.
"""
import sys
import time
from fractions import Fraction as Fr
from itertools import combinations, permutations

import flint
from flint import fmpq_mat, fmpq_poly

T0 = time.time()


def fq(x):
    if isinstance(x, Fr):
        return flint.fmpq(x.numerator, x.denominator)
    if isinstance(x, int):
        return flint.fmpq(x)
    return x


def tofr(x):
    if isinstance(x, flint.fmpq):
        return Fr(int(x.p), int(x.q))
    return Fr(x)


def mk(r, c, lst):
    return fmpq_mat(r, c, [fq(x) for x in lst])
NCHECK = 0


def ok(cond, msg):
    global NCHECK
    NCHECK += 1
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)


def say(msg):
    print(f"[{time.time() - T0:6.1f} s] {msg}")


# ============================================================ exact Q(sqrt5) matrices
def zero(n, m): return fmpq_mat(n, m)


def qm(A, B=None):
    return (A, B if B is not None else zero(A.nrows(), A.ncols()))


def qadd(X, Y): return (X[0] + Y[0], X[1] + Y[1])
def qsub(X, Y): return (X[0] - Y[0], X[1] - Y[1])
def qmul(X, Y): return (X[0] * Y[0] + 5 * (X[1] * Y[1]), X[0] * Y[1] + X[1] * Y[0])
def qT(X): return (X[0].transpose(), X[1].transpose())
def qconj(X): return (X[0], -X[1])
def qbr(X, Y): return qsub(qmul(X, Y), qmul(Y, X))


def qscal(s, X):  # s = (a, b) = a + b sqrt5
    a, b = fq(tofr(s[0])), fq(tofr(s[1]))
    return (a * X[0] + 5 * b * X[1], a * X[1] + b * X[0])


def qiszero(X): return X[0] == zero(X[0].nrows(), X[0].ncols()) and X[1] == zero(X[1].nrows(), X[1].ncols())


def sinv(s):  # inverse of a + b sqrt5
    a, b = tofr(s[0]), tofr(s[1]); n = a * a - 5 * b * b
    return (a / n, -b / n)


def entries(X):
    n, m = X[0].nrows(), X[0].ncols()
    return [(X[0][i, j], X[1][i, j]) for i in range(n) for j in range(m)]


def upper(X):
    n = X[0].nrows()
    return [(X[0][i, j], X[1][i, j]) for i in range(n) for j in range(i, n)]


def realify_cols(cols):
    """cols: list of N column vectors, each a list of r pairs (a, b). Returns the realified 2r x 2N fmpq_mat of
    the Q(sqrt5)-linear map x -> sum x_k col_k (x = xa + sqrt5 xb)."""
    N = len(cols); r = len(cols[0])
    M = fmpq_mat(2 * r, 2 * N)
    for k, c in enumerate(cols):
        for i, (a, b) in enumerate(c):
            if a:
                a = fq(a); M[i, k] = a; M[r + i, N + k] = a
            if b:
                b = fq(b); M[i, N + k] = 5 * b; M[r + i, k] = b
    return M


def qrank_cols(cols):
    """Q(sqrt5)-rank (= real rank) of the span of the given column vectors."""
    rk = realify_cols(cols).rank()
    ok(rk % 2 == 0, "realified rank is even")
    return rk // 2


def nullspace_real(M):
    R, rk = M.rref()
    n = M.ncols(); piv = []; row = 0
    for c in range(n):
        if row < rk and R[row, c] != 0:
            piv.append(c); row += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        v = [Fr(0)] * n; v[f] = Fr(1)
        for i, p in enumerate(piv):
            v[p] = -Fr(int(R[i, f].p), int(R[i, f].q))
        basis.append(v)
    return basis


def solve_span(basis_mats, constraint):
    """Kernel of x -> constraint(sum x_k E_k) over Q(sqrt5); constraint returns a list of pairs. Returns the
    kernel's Q(sqrt5)-dimension and a spanning list of Q(sqrt5) matrices."""
    cols = [constraint(E) for E in basis_mats]
    M = realify_cols(cols)
    N = len(basis_mats)
    ns = nullspace_real(M)
    ok(len(ns) % 2 == 0, "realified kernel has even dimension")
    span = []
    for v in ns:
        xa, xb = v[:N], v[N:]
        X = None
        for k in range(N):
            if xa[k] or xb[k]:
                t = qscal((xa[k], xb[k]), basis_mats[k])
                X = t if X is None else qadd(X, t)
        span.append(X)
    return len(ns) // 2, span


def in_span(X, mats):
    return qrank_cols([entries(Y) for Y in mats] + [entries(X)]) == qrank_cols([entries(Y) for Y in mats])


# ============================================================ A. geometry (own; Z[phi] = pairs (a, b) = a + b*phi)
def zsub(x, y): return (x[0] - y[0], x[1] - y[1])
def zadd(x, y): return (x[0] + y[0], x[1] + y[1])
def zmul(x, y): return (x[0] * y[0] + x[1] * y[1], x[0] * y[1] + x[1] * y[0] + x[1] * y[1])
def zneg(x): return (-x[0], -x[1])
def zfloat(x): return x[0] + x[1] * (1 + 5 ** 0.5) / 2
def zq5(x): return (Fr(x[0]) + Fr(x[1], 2), Fr(x[1], 2))     # a + b phi = (a + b/2) + (b/2) sqrt5


ZERO = (0, 0)
V = []
for s1 in (1, -1):
    for s2 in (1, -1):
        t = (ZERO, (s1, 0), (0, s2))
        for c in (t, (t[1], t[2], t[0]), (t[2], t[0], t[1])):
            if c not in V:
                V.append(c)
ok(len(V) == 12, "12 icosahedron vertices (0, +-1, +-phi) and cyclic shifts")


def sqd(u, v):
    s = ZERO
    for i in range(3):
        d = zsub(u[i], v[i]); s = zadd(s, zmul(d, d))
    return s


ADJ = [[sqd(V[i], V[j]) == (4, 0) for j in range(12)] for i in range(12)]
ok(all(sum(r) == 5 for r in ADJ), "5-regular graph, 30 edges")
ANTI = tuple(V.index(tuple(zneg(x) for x in v)) for v in V)
NBR = [frozenset(j for j in range(12) if ADJ[i][j]) for i in range(12)]


def automorphisms():
    res, perm, used = [], [-1] * 12, [False] * 12

    def bt(i):
        if i == 12:
            res.append(tuple(perm)); return
        for t in range(12):
            if not used[t] and all(ADJ[i][j] == ADJ[t][perm[j]] for j in range(i)):
                perm[i] = t; used[t] = True
                bt(i + 1)
                used[t] = False
    bt(0)
    return res


def comp(p, q): return tuple(p[q[i]] for i in range(len(q)))
def inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p): r[x] = i
    return tuple(r)


def closure(gens, n=12):
    e = tuple(range(n)); G = {e}; fr = [e]
    while fr:
        nw = []
        for g in fr:
            for h in gens:
                x = comp(g, h)
                if x not in G:
                    G.add(x); nw.append(x)
        fr = nw
    return G


IH = automorphisms()
ok(len(IH) == 120 and ANTI in IH, "|Aut(icosahedron graph)| = 120, contains the antipodal map")
A5 = sorted(closure({comp(comp(a, b), comp(inv(a), inv(b))) for a in IH for b in IH}))
ok(len(A5) == 60 and ANTI not in A5, "A5 = [I_h, I_h], order 60")


def order(g):
    e = tuple(range(len(g))); k, x = 1, g
    while x != e:
        x = comp(x, g); k += 1
    return k


ORD = {g: order(g) for g in A5}
HALF = (Fr(1, 2), Fr(1, 2))         # phi
HALFC = (Fr(1, 2), Fr(-1, 2))       # 1 - phi


def chi3(g):
    o = ORD[g]
    if o == 1: return (Fr(3), Fr(0))
    if o == 2: return (Fr(-1), Fr(0))
    if o == 3: return (Fr(0), Fr(0))
    v = [x for x in range(12) if g[x] == x][0]            # rotation angle 2pi/5 iff a neighbour goes to an adjacent one
    n = next(iter(NBR[v]))
    return HALF if ADJ[n][g[n]] else HALFC


def chi3p(g):
    a, b = chi3(g); return (a, -b)


CHI = {"1": lambda g: (Fr(1), Fr(0)), "3": chi3, "3p": chi3p,
       "4": lambda g: (Fr({1: 4, 2: 0, 3: 1, 5: -1}[ORD[g]]), Fr(0)),
       "5": lambda g: (Fr({1: 5, 2: 1, 3: -1, 5: 0}[ORD[g]]), Fr(0))}
DIM = {"1": 1, "3": 3, "3p": 3, "4": 4, "5": 5}
for a in CHI:
    for b in CHI:
        s = (Fr(0), Fr(0))
        for g in A5:
            x, y = CHI[a](g), CHI[b](g)
            s = (s[0] + x[0] * y[0] + 5 * x[1] * y[1], s[1] + x[0] * y[1] + x[1] * y[0])
        ok(s == ((Fr(60) if a == b else Fr(0)), Fr(0)), f"character orthogonality {a},{b}")

FACES = sorted({frozenset((i, j, k)) for i in range(12) for j in NBR[i] for k in NBR[i] & NBR[j]}, key=sorted)
ok(len(FACES) == 20, "20 faces")
FIDX = {f: i for i, f in enumerate(FACES)}
FPERM = {g: tuple(FIDX[frozenset(g[v] for v in f)] for f in FACES) for g in A5}
PANTI = tuple(FIDX[frozenset(ANTI[v] for v in f)] for f in FACES)


def permmat(p):
    M = fmpq_mat(20, 20)
    for b in range(20):
        M[p[b], b] = 1
    return M


PM = {g: permmat(FPERM[g]) for g in A5}
PMT = {g: PM[g].transpose() for g in A5}
PA = qm(permmat(PANTI))
I20 = fmpq_mat(20, 20)
for i in range(20):
    I20[i, i] = 1


def proj(name):
    A, B = zero(20, 20), zero(20, 20)
    for g in A5:
        a, b = CHI[name](g)
        if a: A += fq(Fr(DIM[name], 60) * a) * PM[g]
        if b: B += fq(Fr(DIM[name], 60) * b) * PM[g]
    return (A, B)


P = {k: proj(k) for k in CHI}
for k in P:
    ok(qmul(P[k], P[k]) == P[k] and qT(P[k]) == P[k], f"P_{k} is an orthogonal projector")
    ok(sum(P[k][0][i, i] for i in range(20)) == {"1": 1, "3": 3, "3p": 3, "4": 8, "5": 5}[k] and
       all(P[k][1][i, i] == 0 for i in range(20)) or k in ("3", "3p"), f"rank of P_{k}")
tot = P["1"]
for k in ("3", "3p", "4", "5"):
    tot = qadd(tot, P[k])
ok(tot == qm(I20), "face character 1 + 3 + 3' + 2*4 + 5: projectors sum to the identity")
EVEN = (fq(Fr(1, 2)) * (I20 + PA[0]), zero(20, 20))
ok(qmul(EVEN, P["3"]) == qm(zero(20, 20)) and qmul(EVEN, P["3p"]) == qm(zero(20, 20)),
   "3 and 3' are odd under the antipodal map (iota3 and O7:3')")
ok(qmul(EVEN, P["5"]) == P["5"], "5 is even (E9:5)")
ok(qmul(EVEN, P["4"])[0].rank() == 4, "the hidden 8 = E9:4 + O7:4")


def colvec(vals):  # list of 20 pairs -> q-column (20 x 1)
    A, B = fmpq_mat(20, 1), fmpq_mat(20, 1)
    for i, (a, b) in enumerate(vals):
        A[i, 0] = fq(a); B[i, 0] = fq(b)
    return (A, B)


# iota3 coordinates x_i(f) = sum of the 3 vertex coordinates (3 x face centre); u = Galois conjugate
X3 = [colvec([zq5(sum_v) for sum_v in
              [(lambda f: (sum(V[v][i][0] for v in f), sum(V[v][i][1] for v in f)))(f) for f in FACES]])
      for i in range(3)]
U3 = [qconj(x) for x in X3]
for x in X3:
    ok(qmul(P["3"], x) == x, "face-normal coordinates lie in iota3 = the 3-isotypic part")
for u in U3:
    ok(qmul(P["3p"], u) == u, "their Galois conjugates lie in O7:3'")
cbar = qmul(qT(U3[0]), U3[0])
cval = (tofr(cbar[0][0, 0]), tofr(cbar[1][0, 0]))
for i in range(3):
    for j in range(3):
        g = qmul(qT(U3[i]), U3[j])
        ok((tofr(g[0][0, 0]), tofr(g[1][0, 0])) == (cval if i == j else (0, 0)), "u_i orthogonal, equal norms")
cxv = qmul(qT(X3[0]), X3[0])
cx = (tofr(cxv[0][0, 0]), tofr(cxv[1][0, 0]))
for i in range(3):
    for j in range(3):
        g = qmul(qT(X3[i]), X3[j])
        ok((tofr(g[0][0, 0]), tofr(g[1][0, 0])) == (cx if i == j else (0, 0)), "x_i orthogonal, equal norms")


def outer(a, b): return qmul(a, qT(b))


# ---- W = sum of the 12 oriented vertex pentagrams
def triple(a, b, c):
    s = ZERO
    for (i, j, k), sg in (((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((0, 2, 1), -1), ((2, 1, 0), -1), ((1, 0, 2), -1)):
        t = zmul(zmul(a[i], b[j]), c[k])
        s = zadd(s, t if sg > 0 else zneg(t))
    return zfloat(s)


Wint = [[0] * 20 for _ in range(20)]
for v in range(12):
    nb = list(NBR[v]); cyc = [nb[0]]
    while len(cyc) < 5:
        nxt = [w for w in NBR[cyc[-1]] & NBR[v] if w not in cyc]
        cyc.append(nxt[0])
    vsub = lambda p, q: tuple(zsub(p[i], q[i]) for i in range(3))
    if triple(V[v], vsub(V[cyc[0]], V[v]), vsub(V[cyc[1]], V[v])) < 0:
        cyc.reverse()
    F = [FIDX[frozenset((v, cyc[i], cyc[(i + 1) % 5]))] for i in range(5)]
    for i in range(5):
        a, b = F[i], F[(i + 2) % 5]
        Wint[b][a] += 1; Wint[a][b] -= 1
Wm = fmpq_mat(20, 20, [x for r in Wint for x in r])
W = qm(Wm)
ok(Wm.transpose() == -Wm, "W antisymmetric (integer matrix)")
ok(all(PM[g] * Wm == Wm * PM[g] for g in A5), "W commutes with A5")
ok(PA[0] * Wm * PA[0] == -Wm, "W is I_h-odd (P W P = -W)")
ok(Wm * Wm == -15 * P["4"][0] and P["4"][1] == zero(20, 20), "W^2 = -15 P_H exactly (P_H = the chi4 projector)")
say("A: own face space, A5, projectors, W built; W^2 = -15 P_H")

# ---- bases: iota3 (X3), K = [u0,u1,u2, s1..s5], H (8 rational columns of P_4)
QB = []  # rational orthogonal basis of Sym^2_0(R^3)
for (i, j) in ((0, 1), (0, 2), (1, 2)):
    Q = [[Fr(0)] * 3 for _ in range(3)]; Q[i][j] = Q[j][i] = Fr(1); QB.append(Q)
QB.append([[Fr(1), 0, 0], [0, Fr(-1), 0], [0, 0, 0]])
QB.append([[Fr(1), 0, 0], [0, Fr(1), 0], [0, 0, Fr(-2)]])
QB = [[[Fr(x) for x in r] for r in Q] for Q in QB]


def tr(A): return sum(A[i][i] for i in range(3))
def mat3mul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def mat3sub(A, B): return [[A[i][j] - B[i][j] for j in range(3)] for i in range(3)]


EPS = {p: (1 if sum(1 for a, b in combinations(p, 2) if a > b) % 2 == 0 else -1) for p in permutations(range(3))}


def eps(a, b, c): return EPS.get((a, b, c), 0)


ELL = [[[Fr(-eps(a, j, k)) for k in range(3)] for j in range(3)] for a in range(3)]   # ell_a v = e_a x v


def adQ(a):  # 5 x 5 matrix of Q -> [ell_a, Q] in the basis QB
    M = [[Fr(0)] * 5 for _ in range(5)]
    for b, Qb in enumerate(QB):
        C = mat3sub(mat3mul(ELL[a], Qb), mat3mul(Qb, ELL[a]))
        for c, Qc in enumerate(QB):
            M[c][b] = tr(mat3mul(Qc, C)) / tr(mat3mul(Qc, Qc))
        # reconstruct exactly
        R = [[sum(M[c][b] * QB[c][i][j] for c in range(5)) for j in range(3)] for i in range(3)]
        ok(R == C, "[ell_a, Q] lies in Sym^2_0 and is expanded exactly")
    return M


ADQ = [adQ(a) for a in range(3)]


def hadamard(a, b):  # pointwise product of two q-columns
    A, B = fmpq_mat(20, 1), fmpq_mat(20, 1)
    for i in range(20):
        x0, x1, y0, y1 = a[0][i, 0], a[1][i, 0], b[0][i, 0], b[1][i, 0]
        A[i, 0] = x0 * y0 + 5 * x1 * y1; B[i, 0] = x0 * y1 + x1 * y0
    return (A, B)


UU = [[hadamard(U3[j], U3[k]) for k in range(3)] for j in range(3)]
S5 = []
for Q in QB:
    s = qm(fmpq_mat(20, 1))
    for j in range(3):
        for k in range(3):
            if Q[j][k]:
                s = qadd(s, qscal((Q[j][k], Fr(0)), UU[j][k]))
    S5.append(s)
for s in S5:
    ok(qmul(P["5"], s) == s, "Phi(Q) = sum Q_jk u_j u_k lies in E9:5")
G5 = [[qmul(qT(S5[b]), S5[c]) for c in range(5)] for b in range(5)]
d5 = (tofr(G5[0][0][0][0, 0]), tofr(G5[0][0][1][0, 0]))
for b in range(5):
    for c in range(5):
        want = (d5[0] * tr(mat3mul(QB[b], QB[c])) / 2, d5[1] * tr(mat3mul(QB[b], QB[c])) / 2)
        ok((tofr(G5[b][c][0][0, 0]), tofr(G5[b][c][1][0, 0])) == want, "Phi is a scaled isometry on Sym^2_0 (Gram = d tr(QQ')/2)")
say(f"A: K = O7:3' + E9:5 coordinatised; |u|^2 = {cval[0]}+{cval[1]}*sqrt5, Phi-scale {d5[0]}+{d5[1]}*sqrt5")

# so(3)_rot on K
cinv = sinv(cval)
L = []
for a in range(3):
    La = qm(zero(20, 20))
    for j in range(3):
        for k in range(3):
            e = eps(a, j, k)
            if e:
                La = qadd(La, qscal((Fr(e) * cinv[0], Fr(e) * cinv[1]), outer(U3[k], U3[j])))
    # 5-block: s_b -> sum_c ADQ[a][c][b] s_c ; left inverse of s_b: s_b^T / (d5 * tr(Q_b^2)/2)
    for b in range(5):
        nb = sinv((d5[0] * tr(mat3mul(QB[b], QB[b])) / 2, d5[1] * tr(mat3mul(QB[b], QB[b])) / 2))
        for c in range(5):
            if ADQ[a][c][b]:
                coef = (ADQ[a][c][b] * nb[0], ADQ[a][c][b] * nb[1])
                La = qadd(La, qscal(coef, outer(S5[c], S5[b])))
    L.append(La)
for a in range(3):
    ok(qT(L[a]) == qscal((Fr(-1), Fr(0)), L[a]), "L_a antisymmetric for the face inner product")
    for j in range(3):
        want = qm(fmpq_mat(20, 1))
        for k in range(3):
            if eps(k, a, j):
                want = qadd(want, qscal((Fr(eps(k, a, j)), Fr(0)), U3[k]))
        ok(qmul(L[a], U3[j]) == want, "L_a acts on O7:3' as e_a x (.) in the u-frame")
ok(qbr(L[0], L[1]) == L[2] and qbr(L[1], L[2]) == L[0] and qbr(L[2], L[0]) == L[1], "[L_a, L_b] = eps_abc L_c")
# so(3)_rot is A5-stable (A5 normalises it): conjugates stay in span L
for g in A5[:12]:
    for a in range(3):
        C = (PM[g] * L[a][0] * PMT[g], PM[g] * L[a][1] * PMT[g])
        ok(in_span(C, L), "A5 normalises so(3)_rot")
say("A: so(3)_rot on K built (L_a antisymmetric, so(3) relations, A5-normalised)")

KCOLS = U3 + S5


def soK_basis():
    out = []
    for a, b in combinations(range(8), 2):
        out.append(qsub(outer(KCOLS[a], KCOLS[b]), outer(KCOLS[b], KCOLS[a])))
    return out


SOK = soK_basis()
ok(qrank_cols([entries(X) for X in SOK]) == 28, "so(K) has dimension 28")


def casimir(X):
    out = qm(zero(20, 20))
    for a in range(3):
        out = qadd(out, qbr(L[a], qbr(L[a], X)))
    return out


def isotypic_so3(j):
    lam = -j * (j + 1)
    dim, span = solve_span(SOK, lambda X: upper(qsub(casimir(X), qscal((Fr(lam), Fr(0)), X))))
    return dim, span


dims = {j: isotypic_so3(j)[0] for j in range(5)}
ok(dims == {0: 0, 1: 9, 2: 5, 3: 14, 4: 0}, f"so(K) = 3 D1 + D2 + 2 D3 under so(3)_rot (dims {dims})")
_, D2 = isotypic_so3(2)
# a basis of the D2 part (pick 5 independent)
D2b = []
for X in D2:
    if qrank_cols([entries(Y) for Y in D2b + [X]]) > len(D2b):
        D2b.append(X)
ok(len(D2b) == 5, "the spin-2 component of so(K) is 5-dim (multiplicity 1)")
G3P = L + D2b
ok(qrank_cols([entries(X) for X in G3P]) == 8, "g3' = so(3)_rot + D2 has dimension 8")
for X, Y in combinations(G3P, 2):
    ok(in_span(qbr(X, Y), G3P), "g3' is closed under the bracket")
# compact simple of dim 8 => su(3): Killing form negative definite and [g, g] = g
brs = [qbr(X, Y) for X, Y in combinations(G3P, 2)]
ok(qrank_cols([entries(Z) for Z in brs]) == 8, "[g3', g3'] = g3' (perfect)")
say("A: g3' := so(3)_rot + D2 is an 8-dim perfect subalgebra of so(K)")

# A5 typing of g3' and of so(K) via isotypic projectors on conjugation
def conj_proj(name, X):
    A, B = zero(20, 20), zero(20, 20)
    for g in A5:
        a, b = CHI[name](g)
        C = PM[g] * X[0] * PMT[g]; Cb = PM[g] * X[1] * PMT[g]
        f = Fr(DIM[name], 60)
        if a: A += fq(f * a) * C; B += fq(f * a) * Cb
        if b: A += fq(f * 5 * b) * Cb; B += fq(f * b) * C
    return (A, B)


def typing(mats):
    out = {}
    for k in CHI:
        r = qrank_cols([entries(conj_proj(k, X)) for X in mats])
        ok(r % DIM[k] == 0, "isotypic rank divisible by the irrep dimension")
        if r: out[k] = r // DIM[k]
    return out


ty = typing(SOK)
ok(ty == {"3": 2, "3p": 3, "4": 2, "5": 1}, f"so(K) = 2*3 + 3*3' + 2*4 + 5 ({ty})")
ok(typing(L) == {"3p": 1} and typing(D2b) == {"5": 1}, "g3' is typed 3' + 5 (so(3)_rot = 3', D2 = 5)")
P5soK = [conj_proj("5", X) for X in SOK]
ok(qrank_cols([entries(X) for X in P5soK]) == 5 and all(in_span(X, D2b) for X in P5soK),
   "the 5-isotypic part of so(K) is exactly the D2 part of g3'")
say("A: typings of so(K) and g3' confirmed")

# ---- Theorem 1: centraliser of W in S = so(iota3) + so(E9 + O7)
HC = []
for j in range(20):
    c = fmpq_mat(20, 1)
    for i in range(20):
        c[i, 0] = P["4"][0][i, j]
    if fmpq_mat(20, len(HC) + 1, [x for i in range(20) for x in ([h[0][i, 0] for h in HC] + [c[i, 0]])]).rank() > len(HC):
        HC.append(qm(c))
    if len(HC) == 8:
        break
ok(len(HC) == 8, "8 rational columns span H")
E16 = KCOLS + HC
S_BASIS = [qsub(outer(X3[a], X3[b]), outer(X3[b], X3[a])) for a, b in combinations(range(3), 2)]
S_BASIS += [qsub(outer(E16[a], E16[b]), outer(E16[b], E16[a])) for a, b in combinations(range(16), 2)]
ok(qrank_cols([entries(X) for X in S_BASIS]) == 123, "S = so(iota3) + so(E9 + O7) has dimension 123")
SOI = S_BASIS[:3]
dimU4, U4span = solve_span([qsub(outer(HC[a], HC[b]), outer(HC[b], HC[a])) for a, b in combinations(range(8), 2)],
                           lambda X: upper(qbr(X, W)))
ok(dimU4 == 16, "u(4)_J = {Y in so(H): YJ = JY} has dimension 16")
U4b = []
for X in U4span:
    if qrank_cols([entries(Y) for Y in U4b + [X]]) > len(U4b):
        U4b.append(X)
ok(len(U4b) == 16, "u(4)_J basis")
dimZ, Zspan = solve_span(S_BASIS, lambda X: upper(qbr(X, W)))
ok(dimZ == 47, "Theorem 1: dim z_S(W) = 47")
ZB = SOI + U4b + SOK
ok(qrank_cols([entries(X) for X in ZB]) == 47 and all(qiszero(qbr(X, W)) for X in ZB),
   "Theorem 1: z_S(W) = so(iota3) + u(4)_J + so(K) (3 + 16 + 28, independent, all commute with W)")
ok(typing(SOI) == {"3": 1}, "so(iota3) = 3")
ok(typing(U4b) == {"1": 1, "3": 1, "3p": 1, "4": 1, "5": 1}, "u(4)_J = 1 + 3 + 3' + 4 + 5")
inv1 = [conj_proj("1", X) for X in ZB]
ok(qrank_cols([entries(X) for X in inv1]) == 1 and in_span(W, inv1) and conj_proj("1", W) == W,
   "Theorem 1: z^A5 = RW")
say("A: Theorem 1 re-derived (47 = 3 + 16 + 28, typing, z^A5 = RW)")

# ---- f1, f3, f4 and the su(2) inputs of Theorem 2
F1 = SOI


def basis_of(mats, k):
    out = []
    for X in mats:
        if qrank_cols([entries(Y) for Y in out + [X]]) > len(out):
            out.append(X)
        if len(out) == k:
            break
    return out


F3 = basis_of([conj_proj("3", X) for X in U4b], 3)
F4 = basis_of([conj_proj("3p", X) for X in U4b], 3)
ok(len(F3) == 3 and len(F4) == 3, "f3 (3-part of u(4)_J) and f4 (3'-part) are 3-dim")
for nm, Fm in (("f1", F1), ("f3", F3), ("f4", F4)):
    brk = [qbr(X, Y) for X, Y in combinations(Fm, 2)]
    ok(all(in_span(Z, Fm) for Z in brk) and qrank_cols([entries(Z) for Z in brk]) == 3,
       f"{nm} is closed and perfect, so isomorphic to su(2) (mu != 0)")
ok(all(qiszero(qbr(X, Y)) for X in F3 for Y in F4), "[f3, f4] = 0")
ok(all(qiszero(qbr(X, Y)) for X in F1 for Y in F3 + F4), "f1 commutes with u(4)_J")
cent_f3_in_u4 = solve_span(U4b, lambda X: sum((upper(qbr(X, Y)) for Y in F3), []))
ok(cent_f3_in_u4[0] == 4 and all(in_span(Y, cent_f3_in_u4[1]) for Y in F4 + [W]),
   "centraliser of f3 in u(4)_J = RW + f4 (f3 acts as spin 1/2 x C^2, u(4) > u(2) + su(2))")
cent_f4_in_u4 = solve_span(U4b, lambda X: sum((upper(qbr(X, Y)) for Y in F4), []))
ok(cent_f4_in_u4[0] == 4 and all(in_span(Y, cent_f4_in_u4[1]) for Y in F3 + [W]),
   "centraliser of f4 in u(4)_J = RW + f3")
# isotypic data of so(iota3) + u(4)_J
ty2 = typing(SOI + U4b)
ok(ty2 == {"1": 1, "3": 2, "3p": 1, "4": 1, "5": 1}, f"so(iota3) + u(4)_J = 1 + 2*3 + 3' + 4 + 5 ({ty2})")
# centraliser of g3' in so(K) is 0 (K is an absolutely irreducible g3'-module of real type)
cz = solve_span(SOK, lambda X: sum((upper(qbr(X, Y)) for Y in G3P), []))
ok(cz[0] == 0, "z_{so(K)}(g3') = 0")
# no A5-stable su(3) in u(4)_J: such an su(3) is sigma + 5 and contains the unique 5 of u(4)_J, whose brackets
# would have to span exactly a 3-dim sigma-typed space
P5u = basis_of([conj_proj("5", X) for X in U4b], 5)
ok(len(P5u) == 5, "the 5-isotypic part of u(4)_J is 5-dim")
brk5 = [qbr(X, Y) for X, Y in combinations(P5u, 2)]
r5 = qrank_cols([entries(Z) for Z in brk5])
ty5 = typing(brk5)
ok(not (r5 == 3 and set(ty5) <= {"3", "3p"}), f"[5,5] in u(4)_J is not a 3-dim 3- or 3'-typed space (rank {r5}, {ty5}): "
   "no A5-stable su(3) in u(4)_J")
# A5-stable su(3) in so(K): contains the unique 5 = D2 part, and [D2, D2] = so(3)_rot, so it is g3'
brD2 = [qbr(X, Y) for X, Y in combinations(D2b, 2)]
ok(qrank_cols([entries(Z) for Z in brD2]) == 3 and all(in_span(Z, L) for Z in brD2), "[D2, D2] = so(3)_rot")
say("A: Theorem 2 inputs: f1, f3, f4 su(2)s; centralisers in u(4)_J; z_{so(K)}(g3') = 0; su(3) uniqueness")

# ---- Theorem 3: the general bound and the table
gens_W_g3 = [W] + G3P


def cent(basis, gens):
    return solve_span(basis, lambda X: sum((upper(qbr(X, Y)) for Y in gens), []))


SO20 = [qm(fmpq_mat(20, 20, [(1 if (i, j) == (a, b) else -1 if (i, j) == (b, a) else 0)
                            for i in range(20) for j in range(20)])) for a, b in combinations(range(20), 2)]
d20, z20 = cent(SO20, gens_W_g3)
ok(d20 == 22, "z_so(20)(W, g3') has dimension 22 = dim so(1 + iota3) + dim u(4)_J")
ok(all(qiszero(qbr(X, Y)) for X in z20 for Y in SOK), "z_so(20)(W, g3') commutes with all of so(K)")
dS, zS = cent(S_BASIS, gens_W_g3)
ok(dS == 19 and all(in_span(X, SOI + U4b) for X in zS), "z_S(W, g3') = so(iota3) + u(4)_J (19)")
say("A: Theorem 3 bound: any h containing W and g3' has z(h) inside so(1+iota3)+u(4)_J, so so(K) <= z(z(h))")

ROWS = {"f1": F1, "f3": F3, "diag": F1 + F3, "f4": F4}
WANT = {"f1": (16, 32), "f3": (7, 32), "diag": (4, 35), "f4": (7, 32)}
for nm, Fm in ROWS.items():
    d1, Z1 = cent(S_BASIS, gens_W_g3 + Fm)
    d2, Z2 = cent(S_BASIS, Z1)
    ok((d1, d2) == WANT[nm], f"row {nm}: dim z_S(h) = {d1}, dim z_S(z_S(h)) = {d2}")
    ok(all(in_span(Y, Z2) for Y in SOK), f"row {nm}: so(K) <= z_S(z_S(h))")
    if nm == "f1":
        ok(all(in_span(Y, Z1) for Y in U4b), "row f1: z_S(h) = u(4)_J")
        ok(all(in_span(Y, Z2) for Y in SOI + [W]), "row f1: z_S(z_S(h)) = so(iota3) + RW + so(K)")
    if nm == "f3":
        ok(all(in_span(Y, Z1) for Y in SOI + [W] + F4), "row f3: z_S(h) = so(iota3) + RW + f4")
        ok(all(in_span(Y, Z2) for Y in [W] + F3), "row f3: z_S(z_S(h)) = RW + f3 + so(K)")
    if nm == "diag":
        ok(all(in_span(Y, Z1) for Y in [W] + F4), "row diag: z_S(h) = RW + f4")
        ok(all(in_span(Y, Z2) for Y in SOI + [W] + F3), "row diag: z_S(z_S(h)) = so(iota3) + RW + f3 + so(K)")
    if nm == "f4":
        ok(all(in_span(Y, Z1) for Y in SOI + [W] + F3), "row f4: z_S(h) = so(iota3) + RW + f3")
        ok(all(in_span(Y, Z2) for Y in [W] + F4), "row f4: z_S(z_S(h)) = RW + f4 + so(K)")
say("A: Theorem 3 table re-derived (16/32, 7/32, 4/35, 7/32); the diagonal row needs no explicit f1 -> f3 map")

# I_h-stability: conjugation by the antipodal map
def pconj(X): return qmul(qmul(PA, X), PA)


ok(pconj(W) == qscal((Fr(-1), Fr(0)), W), "P W P = -W, so RW is I_h-stable")
for nm, Fm in (("g3'", G3P), ("f1", F1), ("f3", F3), ("f4", F4)):
    ok(all(in_span(pconj(X), Fm) for X in Fm), f"{nm} is I_h-stable")
ok(all(pconj(X) == X for X in F1 + F3), "P acts trivially on f1 and f3, so the diagonal is I_h-stable too")
say("A: all four h_s are I_h-stable")

# ============================================================ B. Theorem 4 in a rational model of K
# V = R^3 (e1..e3, orthonormal) + Sym^2_0 (QB, Gram diag(2,2,2,2,6)); inner product |a|^2 + tr(Q^2).
GV = [Fr(1)] * 3 + [tr(mat3mul(Q, Q)) for Q in QB]
N8 = 8


def mat8(rows): return [[Fr(x) for x in r] for r in rows]


def rotV(a):  # so(3)_rot generator on V in the basis (e, QB)
    M = [[Fr(0)] * 8 for _ in range(8)]
    for j in range(3):
        for k in range(3):
            M[j][k] = ELL[a][j][k]
    for b in range(5):
        for c in range(5):
            M[3 + c][3 + b] = ADQ[a][c][b]
    return M


LV = [rotV(a) for a in range(3)]


def m8mul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(8)) for j in range(8)] for i in range(8)]
def m8sub(A, B): return [[A[i][j] - B[i][j] for j in range(8)] for i in range(8)]
def m8br(A, B): return m8sub(m8mul(A, B), m8mul(B, A))


# so(V): X antisymmetric for G <=> G X antisymmetric <=> X = G^-1 A, A antisymmetric
SOV = []
for a, b in combinations(range(8), 2):
    X = [[Fr(0)] * 8 for _ in range(8)]
    X[a][b] = 1 / GV[a]; X[b][a] = -1 / GV[b]
    SOV.append(X)
for Lm in LV:
    ok(all(GV[i] * Lm[i][j] == -GV[j] * Lm[j][i] for i in range(8) for j in range(8)), "so(3)_rot <= so(V)")

TRIPLES = list(combinations(range(8), 3))                     # 56 coordinates of a 3-form


def form_from(fun):
    return {t: fun(*t) for t in TRIPLES}


def fval(c, i, j, k):
    if len({i, j, k}) < 3:
        return Fr(0)
    srt = sorted((i, j, k)); perm = tuple(srt.index(x) for x in (i, j, k))
    return EPS[perm] * c[tuple(srt)]


def act(X, c):  # (X.c)(e_i, e_j, e_k) = -c(Xe_i, e_j, e_k) - ...
    out = {}
    for (i, j, k) in TRIPLES:
        s = Fr(0)
        for d in range(8):
            if X[d][i]: s -= X[d][i] * fval(c, d, j, k)
            if X[d][j]: s -= X[d][j] * fval(c, i, d, k)
            if X[d][k]: s -= X[d][k] * fval(c, i, j, d)
        out[(i, j, k)] = s
    return out


def cvol(i, j, k):
    if max(i, j, k) < 3:
        return Fr(eps(i, j, k))
    return Fr(0)


def comega_raw(a, s, t):  # a in R^3 index, s, t in Sym^2_0 basis indices: <s, R_a t> = tr(Q_s [ell_a, Q_t])
    C = mat3sub(mat3mul(ELL[a], QB[t]), mat3mul(QB[t], ELL[a]))
    return tr(mat3mul(QB[s], C))


def comega(i, j, k):
    # alternating extension of omega(a, s, t) (one argument in R^3, two in Sym^2_0)
    idx = (i, j, k)
    three = [x for x in idx if x < 3]
    if len(three) != 1:
        return Fr(0)
    p = idx.index(three[0])
    rest = [x for x in idx if x >= 3]
    # move the R^3 argument to the front: sign (-1)^p
    return (-1) ** p * comega_raw(three[0], rest[0] - 3, rest[1] - 3)


CV = form_from(cvol)
CW = form_from(comega)
ok(all(v == 0 for Lm in LV for v in act(Lm, CV).values()), "c_vol is so(3)_rot-invariant")
ok(all(v == 0 for Lm in LV for v in act(Lm, CW).values()), "c_omega is so(3)_rot-invariant")
# (a) so(3)-invariant 3-forms on V: exactly 2
cols = []
for t in TRIPLES:
    e = {u: Fr(int(u == t)) for u in TRIPLES}
    col = []
    for Lm in LV:
        col += [act(Lm, e)[u] for u in TRIPLES]
    cols.append(col)
Minv = mk(len(cols[0]), 56, [cols[c][r] for r in range(len(cols[0])) for c in range(56)])
ok(56 - Minv.rank() == 2, "(a) the so(3)_rot-invariant 3-forms on V form a 2-dim space (= span{c_vol, c_omega})")

# A5-invariant 3-forms on K: exact character formula, chi = chi_3' + chi_5
def qadd_s(x, y): return (x[0] + y[0], x[1] + y[1])
def qmul_s(x, y): return (x[0] * y[0] + 5 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def chiK(g): return qadd_s(chi3p(g), CHI["5"](g))


tot = (Fr(0), Fr(0))
for g in A5:
    c1, c2, c3 = chiK(g), chiK(comp(g, g)), chiK(comp(comp(g, g), g))
    val = qadd_s(qadd_s(qmul_s(qmul_s(c1, c1), c1), qmul_s((Fr(-3), Fr(0)), qmul_s(c2, c1))), qmul_s((Fr(2), Fr(0)), c3))
    tot = qadd_s(tot, (val[0] / 6, val[1] / 6))
ok(tot == (Fr(120), Fr(0)), "(a) dim (Lambda^3 K*)^A5 = (1/60) sum chi_{Lambda^3}(g) = 2 (exact character formula)")
say("B: (a) dim of invariant 3-forms = 2 (A5 by characters; so(3)_rot by direct solve)")

# the model su(3) := so(3)_rot + D2 in so(V) (unique spin-2 component), as on the face space
def casV(X):
    out = [[Fr(0)] * 8 for _ in range(8)]
    for Lm in LV:
        out = [[out[i][j] + v for j, v in enumerate(r)] for i, r in enumerate(m8br(Lm, m8br(Lm, X)))]
    return out


def flat(X): return [X[i][j] for i in range(8) for j in range(8)]


colsC = [[a + b for a, b in zip(flat(casV(X)), flat([[6 * v for v in r] for r in X]))] for X in SOV]  # Cas + 6 = 0: spin 2
MC = mk(64, 28, [colsC[c][r] for r in range(64) for c in range(28)])
nsC = nullspace_real(MC)
ok(len(nsC) == 5, "model: spin-2 component of so(V) is 5-dim")
D2V = [[[sum(v[k] * SOV[k][i][j] for k in range(28)) for j in range(8)] for i in range(8)] for v in nsC]
G8 = LV + D2V
fl = [flat(X) for X in G8]
ok(mk(64, 8, [fl[c][r] for r in range(64) for c in range(8)]).rank() == 8, "model su(3) has dim 8")
for X, Y in combinations(G8, 2):
    Z = flat(m8br(X, Y))
    ok(mk(64, 9, [(fl[c][r] if c < 8 else Z[r]) for r in range(64) for c in range(9)]).rank() == 8,
       "model su(3) closed")
# (b) the g-invariant rays of the pencil: D2 . (c_vol + t c_omega) = 0
A0 = [act(X, CV) for X in D2V]; A1 = [act(X, CW) for X in D2V]
sols = set()
for a0, a1 in zip(A0, A1):
    for u in TRIPLES:
        if a1[u] != 0:
            sols.add(-a0[u] / a1[u])
        else:
            ok(a0[u] == 0, "no constraint without t")
ok(len(sols) == 1, f"(b) exactly one g3'-invariant ray in the pencil: t = {sols}")
KAP = sols.pop()
ok(KAP == -1, "(b) intrinsic normalisation (c_vol = unit volume form, R_a = e_a x on 3'): kappa = -1")
ok(all(v == 0 for Lm in LV for v in act(Lm, CW).values()), "c_omega is fixed by so(3)_rot (no ray from t = infinity)")
# Cartan 3-form <[X, Y], Z> on the model su(3), evaluated through the isomorphism V = su(3) is not needed:
# its ray is the unique invariant one, so it is c_vol + kappa c_omega.
say(f"B: (b) the unique g3'-invariant ray is c_vol + ({KAP}) c_omega in the intrinsic normalisation")


def stab_dim(c):
    colsS = [[act(X, c)[u] for u in TRIPLES] for X in SOV]
    M = mk(56, 28, [colsS[k][r] for r in range(56) for k in range(28)])
    return 28 - M.rank(), M


def mix(t): return {u: CV[u] + t * CW[u] for u in TRIPLES}


dk, _ = stab_dim(mix(KAP))
ok(dk == 8, "(c) stab(c_vol + kappa c_omega) has dimension 8")
ok(all(v == 0 for X in G8 for v in act(X, mix(KAP)).values()), "(c) ... and it is exactly the model su(3) = g3'")
d0, _ = stab_dim(CV)
ok(d0 == 13, "(c) stab(c_vol) has dimension 13 = so(3') + so(5)")
blk = [X for X in SOV if all(X[i][j] == 0 for i in range(3) for j in range(3, 8)) and
       all(X[i][j] == 0 for i in range(3, 8) for j in range(3))]
ok(len(blk) == 13 and all(v == 0 for X in blk for v in act(X, CV).values()), "(c) so(3') + so(5) fixes c_vol")
dinf, _ = stab_dim(CW)
ok(dinf == 3, "(c) stab(c_omega) has dimension 3 (so(3)_rot)")

# complete jump set from the FULL 25-dim complement of so(3)_rot
flL = [flat(X) for X in LV]
comp_basis = []
for X in SOV:
    cand = comp_basis + [X]
    allm = [flat(Y) for Y in LV + cand]
    if mk(64, len(allm), [allm[c][r] for r in range(64) for c in range(len(allm))]).rank() == 3 + len(cand):
        comp_basis.append(X)
ok(len(comp_basis) == 25, "a 25-dim complement C of so(3)_rot in so(V)")
M0 = [[act(X, CV)[u] for u in TRIPLES] for X in comp_basis]
M1 = [[act(X, CW)[u] for u in TRIPLES] for X in comp_basis]


def gram_at(t):
    cols_t = [[a + t * b for a, b in zip(M0[k], M1[k])] for k in range(25)]
    Mt = mk(56, 25, [cols_t[k][r] for r in range(56) for k in range(25)])
    return (Mt.transpose() * Mt).det()


pts = list(range(-25, 26))
vals = [gram_at(Fr(x)) for x in pts]
# Newton interpolation -> d(t) in Q[t], degree <= 50
coef = [Fr(int(v.p), int(v.q)) for v in vals]
n = len(pts)
dd = coef[:]
for j in range(1, n):
    for i in range(n - 1, j - 1, -1):
        dd[i] = (dd[i] - dd[i - 1]) / (pts[i] - pts[i - j])
poly = fmpq_poly([0])
basisp = fmpq_poly([1])
for i in range(n):
    poly += basisp * fmpq_poly([fq(dd[i])])
    basisp *= fmpq_poly([-pts[i], 1])
for x in (Fr(1, 3), Fr(-7, 5), Fr(26), Fr(-31, 2)):
    ok(poly(fq(x)) == gram_at(x), "interpolated d(t) agrees at off-grid points (degree <= 50 is exact)")
ok(poly.degree() == 50, f"d(t) has degree 50 (got {poly.degree()})")
fac = poly.factor()
mult = {}
for f, m in fac[1]:
    mult[str(f)] = (f, m)
import sympy
_x = sympy.Symbol("x")


def nreal(f):  # exact number of distinct real roots (Sturm, sympy count_roots)
    if f.degree() <= 0:
        return 0
    cs = [sympy.Rational(int(c.p), int(c.q)) for c in f.coeffs()]
    return sympy.Poly(list(reversed(cs)), _x).count_roots()


facs = [(f, m, str(f)) for f, m in fac[1]]
mx = {nm: m for f, m, nm in facs}
ok(set(nm for f, m, nm in facs if nreal(f) > 0) <= {"x", "x + 1"},
   f"(c) the only real roots of d(t) are 0 and kappa = -1: {[(nm, m, f.degree()) for f, m, nm in facs]}")
ok(mx.get("x") == 20 and mx.get("x + 1") == 10,
   "(c) d(t) = c t^20 (t+1)^10 r(t): order 20 = 2 x 10 at t = 0 (stab(c_vol) exceeds so(3)_rot by 10 = D1 + D3) and "
   "order 10 = 2 x 5 at kappa (g3' exceeds so(3)_rot by 5 = D2); d is canonical up to a constant (M kills so(3)_rot)")
ok(all(nreal(f) == 0 for f, m, nm in facs if nm not in ("x", "x + 1")),
   "(c) the remaining factors of d(t) have no real root (Sturm count 0 each)")
print("      d(t) factors (factor, multiplicity, degree):", [(nm, m, f.degree()) for f, m, nm in facs])
say("B: (c) complete real jump set {0, kappa}; generic stabiliser so(3)_rot; t = infinity also so(3)_rot")

print()
print(f"REVIEW CERTIFICATE PASSED: {NCHECK} exact checks, {time.time() - T0:.1f} s")
print("Re-derived independently (own face space, own W, own g3', own f3/f4, rational model for Th. 4):")
print("  Th 1: z_S(W) = so(iota3) + u(4)_J + so(K), dim 47; typing; z^A5 = RW  [S taken as so(iota3)+so(E9+O7)]")
print("  Th 2: exactly four A5-stable u(1)+su(2)+su(3) in z: RW + s + g3', s in {f1, f3, diag, f4}; all I_h-stable")
print("  Th 3: z_a(h) <= so(1+iota3) + u(4)_J for every h with W, g3' (a = so(20), S); table 16/32, 7/32, 4/35, 7/32")
print("  Th 4: (a) dim 2; (b) one g3'-invariant ray, kappa = -1 intrinsically; (c) stabilisers 8 / 13 / 3, real jumps")
print("        exactly {0, kappa} from the full 25-dim complement determinant (degree 50)")
