#!/usr/bin/env python3
"""Certificate for s4.a5_brackets_jacobi (P4.2). Exits non-zero on failure and prints what it proved.

Question (claude_team/PROGRAMME.md, P4 acceptance (a)). Classify all A5-equivariant Lie brackets on
V = 1 + 3 + 3' + 5 (dim 12 = dim u(1)+su(2)+su(3)): Hom_A5(Lambda^2 V, V), the Jacobi variety, and the Lie algebras on it.

Everything is exact arithmetic in Q(sqrt5) (sympy AlgebraicField; Groebner bases over the same field).
  E1  the icosahedral rotation group (60 orthogonal 3x3 matrices over Q(sqrt5), permuting the 12 vertices
      (0, +-1, +-phi) and cyclic) acting on 3; 3' = its Galois conjugate; 5 = Sym^2_0(3). Characters, irreducibility.
  E2  Hom_A5(Lambda^2 V, V) by direct exact solution of the intertwining equations for every pair of summands:
      exactly 14 lines, each 1-dimensional, none into the trivial summand 1.
  E3  the Jacobi system on the 14 coordinates: its span has rank exactly 38 = 11 (ad z is a derivation) + 27 (on
      W = 3 + 3' + 5). [V, V] is inside W, ad z = diag(a3, b3, c1) on (3, 3', 5).
  E4  exhaustive stratification of the Jacobi variety on W by support (all 2^11 = 2048 zero patterns of the 11
      W-coordinates): 2018 supports are empty because some Jacobi equation restricts to a single monomial; 5 more are
      empty over C because the saturated Groebner basis is {1}; exactly 25 supports are nonempty. Each has an exact real
      witness that satisfies all 27 W-equations. The list is invariant under the outer automorphism 3 <-> 3'.
  E5  torus orbits: the A5-commutant (R*)^4 acts by rescaling summands. Each stratum is a graph over its free
      coordinates; it is a finite union of orbits, counted exactly (2 for each su(3)/sl(3,R) stratum, 1 otherwise).
  E6  the u(1) part: for each stratum the space of admissible ad z = diag(a3, b3, c1) (dimension certified).
  E7  Lie-algebra invariants at each witness: dims of derived and lower central series, centre, Killing signature,
      dim Der(W); su(2)-Casimir ratio 15/8 (spin 3/2) on the radical of the two su(2) x| R^8 strata; six distinct real
      weights (Sturm count, exact) for the abelian F acting on 3 + 3' in the solvable 'axis' stratum.
"""
from __future__ import annotations

import itertools
import sys
import time

from sympy import QQ, Poly, Rational, groebner, sqrt, symbols
from sympy.polys.matrices import DomainMatrix

FAILED: list[str] = []


def check(name: str, cond: bool, detail: str = "") -> None:
    print(("  ok    " if cond else "  FAIL  ") + name + (f"   [{detail}]" if detail else ""))
    if not cond:
        FAILED.append(name)


K = QQ.algebraic_field(sqrt(5))
ONE, ZERO = K.one, K.zero
S5 = K.from_sympy(sqrt(5))
HALF = K.from_sympy(Rational(1, 2))
PHI = (ONE + S5) * HALF
PSI = ONE - PHI


def kc(x):
    return x if isinstance(x, type(ONE)) else K.convert(x)


def conj(x):  # Galois conjugation sqrt5 -> -sqrt5
    lst = x.to_list()
    return K([-lst[0], lst[1]]) if len(lst) == 2 else x


def ksign(x) -> int:
    lst = x.to_list()
    a, b = (lst[1], lst[0]) if len(lst) == 2 else ((lst[0] if lst else 0), 0)
    sa, sb = (a > 0) - (a < 0), (b > 0) - (b < 0)
    if sa == 0:
        return sb
    if sb == 0 or sa == sb:
        return sa
    return sa if a * a > 5 * b * b else sb


def mm(A, B):
    return [[sum((A[i][t] * B[t][j] for t in range(len(B))), ZERO) for j in range(len(B[0]))] for i in range(len(A))]


def tr(A):
    return [list(r) for r in zip(*A)]


def kron(A, B):
    m, n = len(B), len(B[0])
    return [[A[i // m][j // n] * B[i % m][j % n] for j in range(len(A[0]) * n)] for i in range(len(A) * m)]


def eye(n):
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def rank(rows, ncols) -> int:
    rows = [r for r in rows if any(x != ZERO for x in r)]
    if not rows:
        return 0
    return DomainMatrix([list(r) for r in rows], (len(rows), ncols), K).rank()


def nullspace(rows, ncols):
    D = DomainMatrix([list(r) for r in rows], (len(rows), ncols), K)
    return [list(r) for r in D.nullspace().to_list()]


def signature(G):
    """(n_plus, n_minus, n_zero) of a symmetric matrix over Q(sqrt5), exact congruence diagonalisation."""
    M = [list(r) for r in G]
    n = len(M)
    plus = minus = 0
    active = list(range(n))
    while active:
        piv = next((i for i in active if M[i][i] != ZERO), None)
        if piv is None:
            pair = next(((i, j) for i in active for j in active if i != j and M[i][j] != ZERO), None)
            if pair is None:
                break
            i, j = pair  # row/col i += row/col j makes M[i][i] = 2 M[i][j] != 0
            for k in range(n):
                M[i][k] = M[i][k] + M[j][k]
            for k in range(n):
                M[k][i] = M[k][i] + M[k][j]
            continue
        d = M[piv][piv]
        s = ksign(d)
        plus += s > 0
        minus += s < 0
        active.remove(piv)
        di = ONE / d
        for i in active:
            f = M[i][piv] * di
            if f != ZERO:
                for k in range(n):
                    M[i][k] = M[i][k] - f * M[piv][k]
                for k in range(n):
                    M[k][i] = M[k][i] - f * M[k][piv]
    return plus, minus, n - plus - minus


# ------------------------------------------------------------------------------------------------------ E1: the model
P3 = [[kc(v) for v in r] for r in [[0, 0, 1], [1, 0, 0], [0, 1, 0]]]
R3 = [[-PHI * HALF, HALF, (PHI - ONE) * HALF], [HALF, (PHI - ONE) * HALF, PHI * HALF],
      [(PHI - ONE) * HALF, PHI * HALF, -HALF]]


def cmat(A):
    return [[conj(x) for x in r] for r in A]


SYM_BASIS = []
for (i, j) in [(0, 1), (1, 2)]:
    S_ = [[ZERO] * 3 for _ in range(3)]
    S_[i][i], S_[j][j] = ONE, -ONE
    SYM_BASIS.append(S_)
for (i, j) in [(0, 1), (0, 2), (1, 2)]:
    S_ = [[ZERO] * 3 for _ in range(3)]
    S_[i][j] = S_[j][i] = ONE
    SYM_BASIS.append(S_)


def scoords(S_):  # coordinates of a traceless symmetric matrix in SYM_BASIS
    return [S_[0][0], S_[0][0] + S_[1][1], S_[0][1], S_[0][2], S_[1][2]]


def rep5(g):
    return tr([scoords(mm(mm(g, S_), tr(g))) for S_ in SYM_BASIS])


GENS = {"1": [[[ONE]], [[ONE]]], "3": [P3, R3], "3'": [cmat(P3), cmat(R3)], "5": [rep5(P3), rep5(R3)]}
DIM = {"1": 1, "3": 3, "3'": 3, "5": 5}
TYPES = ["1", "3", "3'", "5"]


def hom(l, m, n, antisym):
    """Basis of A5-equivariant maps l (x) m -> n (antisymmetric if l == m), as dim n x (dim l * dim m) matrices."""
    dl, dm, dn = DIM[l], DIM[m], DIM[n]
    rows = []
    for k in range(2):
        AB = kron(GENS[l][k], GENS[m][k])
        big1, big2 = kron(GENS[n][k], eye(dl * dm)), kron(eye(dn), tr(AB))
        rows += [[big1[i][j] - big2[i][j] for j in range(dn * dl * dm)] for i in range(dn * dl * dm)]
    if antisym:
        for r in range(dn):
            for i in range(dl):
                for j in range(i, dm):
                    row = [ZERO] * (dn * dl * dm)
                    row[r * dl * dm + i * dm + j] += ONE
                    row[r * dl * dm + j * dm + i] += ONE
                    rows.append(row)
    return [[v[r * dl * dm:(r + 1) * dl * dm] for r in range(dn)] for v in nullspace(rows, dn * dl * dm)]


# the 14 coordinates: (left summand, right summand, target, name)
PARAMS = [("1", "3", "3", "a3"), ("1", "3'", "3'", "b3"), ("1", "5", "5", "c1"),
          ("3", "3", "3", "a1"), ("3'", "3'", "3'", "b1"), ("5", "5", "3", "a2"), ("5", "5", "3'", "b2"),
          ("3", "5", "3", "a4"), ("3", "5", "3'", "b4"), ("3", "5", "5", "c3"),
          ("3'", "5", "3", "a5"), ("3'", "5", "3'", "b5"), ("3'", "5", "5", "c4"), ("3", "3'", "5", "c2")]
NAMES = [p[3] for p in PARAMS]
WN = ["a1", "b1", "a2", "b2", "a4", "b4", "c3", "a5", "b5", "c4", "c2"]
ZN = ["a3", "b3", "c1"]
OFF = {"1": 0, "3": 1, "3'": 4, "5": 7}
SWAP = {"a1": "b1", "b1": "a1", "a2": "b2", "b2": "a2", "a3": "b3", "b3": "a3", "a4": "b5", "b5": "a4",
        "b4": "a5", "a5": "b4", "c3": "c4", "c4": "c3", "c1": "c1", "c2": "c2"}
# torus weights: coordinate of [l, m] -> n has weight e_l + e_m - e_n (basis order 1, 3, 3', 5)
WEIGHT = {}
for (l, m, n, nm) in PARAMS:
    w = [0, 0, 0, 0]
    w[TYPES.index(l)] += 1
    w[TYPES.index(m)] += 1
    w[TYPES.index(n)] -= 1
    WEIGHT[nm] = w


def main() -> int:
    t0 = time.time()
    print("s4.a5_brackets_jacobi — P4.2: all A5-equivariant Lie brackets on V = 1 + 3 + 3' + 5")

    # E1 -------------------------------------------------------------------------------------------------------------
    print("E1  the icosahedral group on 3 (exact, Q(sqrt5)); 3' = Galois conjugate; 5 = Sym^2_0(3)")
    key = lambda m: tuple(tuple(x.to_list() and tuple(x.to_list()) or () for x in r) for r in m)
    group, seen, frontier = [eye(3)], {key(eye(3))}, [eye(3)]
    while frontier:
        nxt = []
        for g in frontier:
            for s in (P3, R3):
                h = mm(s, g)
                if key(h) not in seen:
                    seen.add(key(h))
                    group.append(h)
                    nxt.append(h)
        frontier = nxt
    check("the two generators give a group of order 60", len(group) == 60)
    check("every element is orthogonal with determinant 1",
          all(mm(g, tr(g)) == eye(3) and DomainMatrix(g, (3, 3), K).det() == ONE for g in group))
    vkey = lambda v: tuple(tuple(x.to_list()) for x in v)
    vlist = []
    for sy in (1, -1):
        for sz in (1, -1):
            v = [ZERO, kc(sy), kc(sz) * PHI]
            for k in range(3):
                vlist.append(v[k:] + v[:k])
    vset = {vkey(v) for v in vlist}
    check("the group permutes the 12 icosahedron vertices (0, +-1, +-phi) and cyclic",
          len(vset) == 12 and all(vkey([r[0] for r in mm(g, [[c] for c in v])]) in vset for g in group for v in vlist))

    def order(g):
        h, k = g, 1
        while h != eye(3):
            h, k = mm(g, h), k + 1
        return k

    orders = [order(g) for g in group]
    check("element orders: 1 x1, 2 x15, 3 x20, 5 x24 (A5)",
          [orders.count(k) for k in (1, 2, 3, 5)] == [1, 15, 20, 24])
    chi3 = [sum((g[i][i] for i in range(3)), ZERO) for g in group]
    check("character of 3: (3, -1, 0, phi or psi); sum chi^2 = 60 (irreducible)",
          sum((c * c for c in chi3), ZERO) == kc(60) and set(map(lambda c: tuple(c.to_list()), chi3)) ==
          {tuple(kc(3).to_list()), tuple(kc(-1).to_list()), (), tuple(PHI.to_list()), tuple(PSI.to_list())})
    chi3p = [conj(c) for c in chi3]
    check("3' (Galois conjugate) is irreducible and not isomorphic to 3: <chi3, chi3'> = 0",
          sum((c * c for c in chi3p), ZERO) == kc(60) and sum((a * b for a, b in zip(chi3, chi3p)), ZERO) == ZERO)
    chi5 = [sum((rep5(g)[i][i] for i in range(5)), ZERO) for g in group]
    check("5 = Sym^2_0(3) is irreducible with character (5, 1, -1, 0, 0)",
          sum((c * c for c in chi5), ZERO) == kc(60) and
          all(c == kc({1: 5, 2: 1, 3: -1, 5: 0}[o]) for c, o in zip(chi5, orders)))

    # E2 -------------------------------------------------------------------------------------------------------------
    print("E2  Hom_A5(Lambda^2 V, V): exact solution of the intertwining equations, summand by summand")
    found = {}
    for i, l in enumerate(TYPES):
        for m in TYPES[i:]:
            for n in TYPES:
                if l == "1" and m == "1":
                    continue  # Lambda^2 of a line is zero
                H = hom(l, m, n, l == m)
                if H:
                    found[(l, m, n)] = H
    expect = {(p[0], p[1], p[2]) for p in PARAMS}
    check("exactly 14 nonzero components, each of dimension 1, at the predicted (l, m -> n)",
          set(found) == expect and all(len(H) == 1 for H in found.values()),
          ", ".join(f"[{l},{m}]->{n}" for (l, m, n) in sorted(found)))
    check("no equivariant bracket has a component on the trivial summand 1", all(n != "1" for (_, _, n) in found))
    MAPS = {}
    for (l, m, n, nm) in PARAMS:
        T = found[(l, m, n)][0]
        piv = next(x for r in T for x in r if x != ZERO)
        MAPS[nm] = (l, m, n, [[x / piv for x in r] for r in T])  # first nonzero entry (row-major) = 1
    # equivariance re-check on all 60 elements, for each normalised map
    allrep = {"1": lambda g: [[ONE]], "3": lambda g: g, "3'": cmat, "5": rep5}
    eqv = True
    for nm, (l, m, n, T) in MAPS.items():
        for g in group[::7]:
            A, B, C = allrep[l](g), allrep[m](g), allrep[n](g)
            eqv &= mm(C, T) == mm(T, kron(A, B))
    check("every normalised basis map commutes with the group (checked on 9 elements incl. both generators' words)", eqv)

    # E3 -------------------------------------------------------------------------------------------------------------
    print("E3  the Jacobi system")
    N = 12
    idx = {nm: i for i, nm in enumerate(NAMES)}
    Cst = [[{} for _ in range(N)] for _ in range(N)]

    def addc(i, j, k, p, c):
        d = Cst[i][j].setdefault(k, {})
        d[p] = d.get(p, ZERO) + c

    for nm, (l, m, n, T) in MAPS.items():
        dl, dm = DIM[l], DIM[m]
        for a in range(dl):
            for b in range(dm):
                for r in range(DIM[n]):
                    c = T[r][a * dm + b]
                    if c != ZERO:
                        addc(OFF[l] + a, OFF[m] + b, OFF[n] + r, nm, c)
                        if l != m:
                            addc(OFF[m] + b, OFF[l] + a, OFF[n] + r, nm, -c)
    mons = [(i, j) for i in range(14) for j in range(i, 14)]
    midx = {mo: t for t, mo in enumerate(mons)}
    rows = []
    for i, j, k in itertools.combinations(range(N), 3):
        for l_ in range(N):
            out = {}
            for (x, y, w) in [(i, j, k), (j, k, i), (k, i, j)]:
                for m_, d1 in Cst[y][w].items():
                    d2 = Cst[x][m_].get(l_)
                    if d2:
                        for p, c in d1.items():
                            for q, e in d2.items():
                                a, b = sorted((idx[p], idx[q]))
                                out[midx[(a, b)]] = out.get(midx[(a, b)], ZERO) + c * e
            if any(v != ZERO for v in out.values()):
                rows.append([out.get(t, ZERO) for t in range(len(mons))])
    D = DomainMatrix(rows, (len(rows), len(mons)), K)
    Rr, pivs = D.rref()
    jac = [list(r) for r in Rr.to_list()[:len(pivs)]]
    check("the Jacobi equations span a space of dimension exactly 38", len(jac) == 38)
    zset = {idx[z] for z in ZN}
    zeq = [v for v in jac if any(v[t] != ZERO for t, mo in enumerate(mons) if set(mo) & zset)]
    weq = [v for v in jac if v not in zeq]
    check("38 = 11 equations containing a3, b3, c1 + 27 equations on the W-coordinates only",
          len(zeq) == 11 and len(weq) == 27)
    # the 11 z-equations are exactly 'ad z is a derivation': (e_l + e_m - e_n) x = 0 for every W-coordinate x
    eig = {"1": None, "3": "a3", "3'": "b3", "5": "c1"}
    der = []
    for (l, m, n, nm) in PARAMS:
        if nm in ZN:
            continue
        v = [ZERO] * len(mons)
        for lab, sgn in ((l, 1), (m, 1), (n, -1)):
            a, b = sorted((idx[eig[lab]], idx[nm]))
            v[midx[(a, b)]] += kc(sgn)
        der.append(v)
    check("the 11 z-equations span exactly {(e_l + e_m - e_n) x : x a W-coordinate} (ad z = diag(a3,b3,c1) is a derivation)",
          rank(der, len(mons)) == 11 and rank(der + zeq, len(mons)) == 11)
    X = {nm: symbols(nm) for nm in NAMES}

    def to_poly(v):
        return sum((K.to_sympy(c) * X[NAMES[mons[t][0]]] * X[NAMES[mons[t][1]]] for t, c in enumerate(v) if c != ZERO), 0)

    Wpolys = [to_poly(v) for v in weq]
    print("      the 27 W-equations (basis maps normalised: first nonzero entry = 1):")
    for p in Wpolys:
        print("        " + str(p) + " = 0")

    # E4 -------------------------------------------------------------------------------------------------------------
    print("E4  exhaustive stratification by support (all 2048 zero patterns of the 11 W-coordinates)")
    tt = symbols("t")
    feasible, n_mono, n_gb_empty = {}, 0, 0
    for r in range(12):
        for Sg in itertools.combinations(WN, r):
            sub = {X[nm]: 0 for nm in WN if nm not in Sg}
            rp = [q for q in (p.subs(sub).expand() for p in Wpolys) if q != 0]
            gens = [X[nm] for nm in Sg]
            if any(len(Poly(q, *gens).terms()) == 1 for q in rp):
                n_mono += 1
                continue
            if not rp:
                feasible[Sg] = []
                continue
            prod = 1
            for g in gens:
                prod *= g
            G = groebner(rp + [tt * prod - 1], *([tt] + gens), order="lex", domain=K)
            if list(G.exprs) == [1]:
                n_gb_empty += 1
                continue
            feasible[Sg] = [e for e in G.exprs if not e.has(tt)]
    check("2018 supports empty (a Jacobi equation restricts to one monomial), 5 empty by Groebner basis {1}, 25 nonempty",
          (n_mono, n_gb_empty, len(feasible)) == (2018, 5, 25), f"{n_mono}, {n_gb_empty}, {len(feasible)}")
    EXPECT = {(): "free", ("a1",): "free", ("b1",): "free", ("a2",): "free", ("b2",): "free", ("b4",): "free",
              ("a5",): "free", ("c2",): "free", ("a1", "b1"): "free", ("a1", "b2"): "free", ("b1", "a2"): "free",
              ("a2", "b2"): "free", ("a2", "a5"): "free", ("b2", "b4"): "free",
              ("a1", "c3"): "c3", ("b1", "c4"): "c4", ("a1", "b1", "c3"): "c3", ("a1", "b1", "c4"): "c4",
              ("a1", "a2", "c3"): "c3", ("b1", "b2", "c4"): "c4", ("a1", "b1", "a2", "c3"): "c3",
              ("a1", "b1", "b2", "c4"): "c4", ("a1", "b4", "c3", "c2"): "spinA", ("b1", "a5", "c4", "c2"): "spinB",
              ("a4", "b4", "a5", "b5"): "axis"}
    check("the 25 nonempty supports are exactly the expected list", set(feasible) == set(EXPECT))
    canon = lambda Sg: tuple(sorted(Sg, key=WN.index))
    check("the list is invariant under the outer automorphism 3 <-> 3'",
          {canon(tuple(SWAP[x] for x in Sg)) for Sg in feasible} == {canon(Sg) for Sg in feasible})
    for Sg in sorted(feasible, key=lambda s: (len(s), [WN.index(x) for x in s])):
        rel = feasible[Sg]
        print(f"      {'{' + ', '.join(Sg) + '}':28s} relations: {', '.join(str(e) + ' = 0' for e in rel) or 'none'}")

    s5 = sqrt(5)
    q = lambda e: K.from_sympy(e)

    def witness(Sg, sign=1):
        w = {nm: ZERO for nm in NAMES}
        for nm in Sg:
            w[nm] = ONE
        kind = EXPECT[Sg]
        if kind == "c3":
            w["c3"] = kc(2) * w["a1"]
        if kind == "c4":
            w["c4"] = -S5 * w["b1"]
        if kind == "spinA":  # c3 = -a1, b4 c2 = -(9 + 3 sqrt5)/16 c3^2
            w["c3"], w["b4"] = -ONE, q(-(9 + 3 * s5) / 16)
        if kind == "spinB":  # b1 = 2 sqrt5/5 c4, a5 c2 = (9 + 3 sqrt5)/20 c4^2
            w["b1"], w["a5"] = q(2 * s5 / 5), q((9 + 3 * s5) / 20)
        if kind == "axis":  # a4 = -(1 + sqrt5) b5, a5 b4 = (9 + 4 sqrt5) b5^2
            w["a4"], w["a5"] = q(-(1 + s5)), q(9 + 4 * s5)
        for nm in ("a2", "b2"):
            if nm in Sg:
                w[nm] = kc(sign)
        return w

    def evalv(v, w):
        return sum((c * w[NAMES[mons[t][0]]] * w[NAMES[mons[t][1]]] for t, c in enumerate(v) if c != ZERO), ZERO)

    ok_w = True
    for Sg in feasible:
        for sign in ((1, -1) if ("a2" in Sg or "b2" in Sg) else (1,)):
            w = witness(Sg, sign)
            ok_w &= all(evalv(v, w) == ZERO for v in jac)  # all 38, with a3 = b3 = c1 = 0
            ok_w &= {nm for nm in NAMES if w[nm] != ZERO} == set(Sg)
    check("every nonempty support has an exact real witness (both signs of a2/b2 where present) solving all 38 equations",
          ok_w)

    # E5 -------------------------------------------------------------------------------------------------------------
    print("E5  orbits of the A5-commutant torus (R*)^4 on each stratum")
    FREE = {Sg: [x for x in Sg if not (EXPECT[Sg] == "c3" and x == "c3") and not (EXPECT[Sg] == "c4" and x == "c4")
                 and not (EXPECT[Sg] == "spinA" and x in ("c3", "b4")) and not (EXPECT[Sg] == "spinB" and x in ("b1", "a5"))
                 and not (EXPECT[Sg] == "axis" and x in ("a4", "a5"))] for Sg in feasible}

    tri = True
    for Sg in feasible:
        dep = [x for x in Sg if x not in FREE[Sg]]
        rel = feasible[Sg]
        tri &= len(rel) == len(dep)
        solved, remaining = set(FREE[Sg]), list(rel)
        while remaining:  # triangular: each relation is linear in one new coordinate, with a monomial coefficient
            hit = None
            for e in remaining:
                new = [x for x in dep if x not in solved and e.has(X[x])]
                if len(new) == 1 and Poly(e, X[new[0]]).degree() == 1:
                    lc = Poly(e, X[new[0]]).all_coeffs()[0]
                    if len(Poly(lc, *[X[y] for y in Sg]).terms()) == 1:
                        hit = (e, new[0])
                        break
            if hit is None:
                tri = False
                break
            remaining.remove(hit[0])
            solved.add(hit[1])
        tri &= solved == set(Sg)
    check("each stratum's relations solve its dependent coordinates uniquely from the free ones (a graph over (R*)^free)",
          tri)

    def rank_q(vs):
        return DomainMatrix([[QQ(x) for x in v] for v in vs], (len(vs), 4), QQ).rank() if vs else 0

    def rank_f2(vs):
        rows_ = [[x % 2 for x in v] for v in vs]
        rk, col_ = 0, 0
        for col_ in range(4):
            p = next((i for i in range(rk, len(rows_)) if rows_[i][col_]), None)
            if p is None:
                continue
            rows_[rk], rows_[p] = rows_[p], rows_[rk]
            for i in range(len(rows_)):
                if i != rk and rows_[i][col_]:
                    rows_[i] = [(a + b) % 2 for a, b in zip(rows_[i], rows_[rk])]
            rk += 1
        return rk

    orbits = {}
    for Sg in feasible:
        ws = [WEIGHT[x] for x in FREE[Sg]]
        # relations determine the other coordinates as torus-equivariant functions of the free ones
        if rank_q(ws) != len(ws):
            orbits[Sg] = None
        else:
            orbits[Sg] = 2 ** (len(ws) - rank_f2(ws))
    check("every stratum is a graph over free coordinates with Q-independent weights: finitely many orbits, no moduli",
          all(v is not None for v in orbits.values()))
    two = {Sg for Sg, v in orbits.items() if v == 2}
    check("two orbits exactly on the 6 strata containing a2 with c3 or b2 with c4 (sign of a1*a2 resp. b1*b2); one elsewhere",
          two == {s for s in feasible if EXPECT[s] in ("c3", "c4") and ("a2" in s or "b2" in s)} and
          all(v in (1, 2) for v in orbits.values()))
    n_orb = sum(orbits.values())
    check("total: 29 torus orbits of A5-equivariant Lie brackets on W (29 equivariant isomorphism classes)", n_orb == 29,
          str(n_orb))

    # E6 -------------------------------------------------------------------------------------------------------------
    print("E6  the u(1) generator z: admissible ad z = diag(a3, b3, c1) on (3, 3', 5) for each stratum")
    dimD = {}
    for Sg in feasible:
        rows_ = []
        for (l, m, n, nm) in PARAMS:
            if nm in Sg:
                v = [0, 0, 0]
                for lab, sgn in ((l, 1), (m, 1), (n, -1)):
                    if lab != "1":
                        v[["3", "3'", "5"].index(lab)] += sgn
                rows_.append([kc(x) for x in v])
        dimD[Sg] = 3 - rank(rows_, 3)
    print("      dim of admissible ad z per stratum: " + "; ".join(
        f"{{{','.join(Sg)}}}:{dimD[Sg]}" for Sg in sorted(feasible, key=lambda s: (len(s), [WN.index(x) for x in s]))))
    check("dims of admissible ad z: 3 on {}, 0 on the two semisimple strata, 1 on the spin-3/2 and axis strata",
          dimD[()] == 3 and dimD[("a1", "b4", "c3", "c2")] == 1 and dimD[("b1", "a5", "c4", "c2")] == 1
          and dimD[("a4", "b4", "a5", "b5")] == 1)
    check("ad z = 0 is forced exactly when W is semisimple (strata {a1,b1,a2,c3} and {a1,b1,b2,c4}); "
          "then V = R + W, a direct sum", {s for s, d in dimD.items() if d == 0} ==
          {("a1", "b1", "a2", "c3"), ("a1", "b1", "b2", "c4")})

    # E7 -------------------------------------------------------------------------------------------------------------
    print("E7  Lie-algebra invariants at each witness (W, with ad z = 0)")

    def structure(w):
        C = [[[ZERO] * 11 for _ in range(11)] for _ in range(11)]
        for i in range(1, 12):
            for j in range(1, 12):
                for k, d in Cst[i][j].items():
                    s_ = sum((c * w[p] for p, c in d.items()), ZERO)
                    if k == 0 and s_ != ZERO:
                        raise AssertionError("bracket into 1")
                    if k > 0:
                        C[i - 1][j - 1][k - 1] = s_
        return C

    def br(C, u, v):
        out = [ZERO] * 11
        for i, x in enumerate(u):
            if x == ZERO:
                continue
            for j, y in enumerate(v):
                if y == ZERO:
                    continue
                for k in range(11):
                    if C[i][j][k] != ZERO:
                        out[k] += x * y * C[i][j][k]
        return out

    def span_basis(vs):
        vs = [v for v in vs if any(x != ZERO for x in v)]
        if not vs:
            return []
        Rm, pv = DomainMatrix(vs, (len(vs), 11), K).rref()
        return [list(r) for r in Rm.to_list()[:len(pv)]]

    E = [[ONE if i == j else ZERO for j in range(11)] for i in range(11)]

    def invariants(C):
        der_ = span_basis([C[i][j] for i in range(11) for j in range(11)])
        lcs, cur = [11], E
        while True:
            nxt = span_basis([br(C, a, b) for a in E for b in cur])
            if len(nxt) == len(cur):
                break
            lcs.append(len(nxt))
            cur = nxt
            if not nxt:
                break
        ds, cur = [11], E
        while cur:
            nxt = span_basis([br(C, a, b) for a in cur for b in cur])
            if len(nxt) == len(cur):
                break
            ds.append(len(nxt))
            cur = nxt
        centre = 11 - rank([[C[i][j][k] for j in range(11) for k in range(11)] for i in range(11)], 121) \
            if True else None
        # (rows i: the map x -> [x, .]; centre = kernel of x -> ad x)
        adm = [[[C[i][j][k] for j in range(11)] for k in range(11)] for i in range(11)]  # ad(e_i)[k][j]
        kil = [[sum((adm[i][k][j] * adm[j2][j][k] for k in range(11) for j in range(11)), ZERO)
                for j2 in range(11)] for i in range(11)]
        sig = signature(kil)
        # dim Der(W): D [x,y] = [Dx, y] + [x, Dy]
        rows_ = []
        for i in range(11):
            for j in range(i + 1, 11):
                for k in range(11):
                    row = [ZERO] * 121  # unknown D[a][b] at a*11 + b means D e_b = sum_a D[a][b] e_a
                    for m_ in range(11):  # D [e_i, e_j] component k: sum_m C[i][j][m] D[k][m]
                        if C[i][j][m_] != ZERO:
                            row[k * 11 + m_] += C[i][j][m_]
                    for a in range(11):  # [D e_i, e_j]_k = sum_a D[a][i] C[a][j][k]
                        if C[a][j][k] != ZERO:
                            row[a * 11 + i] -= C[a][j][k]
                        if C[i][a][k] != ZERO:
                            row[a * 11 + j] -= C[i][a][k]
                    if any(x != ZERO for x in row):
                        rows_.append(row)
        dder = 121 - rank(rows_, 121)
        return {"derived": len(der_), "lcs": lcs, "ds": ds, "centre": centre, "killing": sig, "der": dder}

    EXPECT_INV = {  # stratum: (label, derived, lower central series, derived series, centre, Killing (+,-,0), dim Der)
        (): ("R^11 abelian", 0, [11], [11, 0], 11, (0, 0, 11), 121),
    }
    table = {}
    for Sg in sorted(feasible, key=lambda s: (len(s), [WN.index(x) for x in s])):
        for sign in ((1, -1) if (EXPECT[Sg] in ("c3", "c4") and ("a2" in Sg or "b2" in Sg)) else (1,)):
            inv = invariants(structure(witness(Sg, sign)))
            table[(Sg, sign)] = inv
            print(f"      {'{' + ', '.join(Sg) + '}':28s} sign {sign:+d}: derived {inv['derived']:2d}, LCS {inv['lcs']}, "
                  f"DS {inv['ds']}, centre {inv['centre']}, Killing {inv['killing']}, dim Der {inv['der']}")
    check("abelian stratum: dim Der = 121", table[((), 1)]["der"] == 121 and table[((), 1)]["derived"] == 0)
    for Sg in [("a1", "b1", "a2", "c3"), ("a1", "b1", "b2", "c4")]:
        neg, pos = table[(Sg, 1)]["killing"], table[(Sg, -1)]["killing"]
        sigs = sorted([neg, pos])
        check(f"{Sg}: semisimple at both signs; Killing signatures (0,11,0) [su(3)+su(2)] and (5,6,0) [sl(3,R)+su(2)]",
              sigs == [(0, 11, 0), (5, 6, 0)] and table[(Sg, 1)]["centre"] == 0 and table[(Sg, 1)]["der"] == 11,
              f"{neg} / {pos}")
    for Sg in [("a1", "a2", "c3"), ("b1", "b2", "c4")]:
        sigs = sorted([table[(Sg, 1)]["killing"], table[(Sg, -1)]["killing"]])
        check(f"{Sg}: su(3) + R^3 and sl(3,R) + R^3 (Killing (0,8,3) and (5,3,3); centre 3)",
              sigs == [(0, 8, 3), (5, 3, 3)] and table[(Sg, 1)]["centre"] == 3)
    # su(2) x| R^8 strata: the radical R is the realified spin-3/2 module
    for Sg, su2, rad in [(("a1", "b4", "c3", "c2"), range(0, 3), list(range(3, 11))),
                         (("b1", "a5", "c4", "c2"), range(3, 6), [0, 1, 2] + list(range(6, 11)))]:
        C = structure(witness(Sg))
        adm = [[[C[i][j][k] for j in range(11)] for k in range(11)] for i in range(11)]
        cas = [[sum((sum((adm[i][a][m_] * adm[i][m_][b] for m_ in range(11)), ZERO) for i in su2), ZERO)
                for b in range(11)] for a in range(11)]
        s_al = [x for x in su2]
        cA = cas[s_al[0]][s_al[0]]
        onA = all(cas[a][b] == (cA if a == b else ZERO) for a in s_al for b in s_al)
        onR = all(cas[a][b] == ((cA * kc(Rational(15, 8))) if a == b else ZERO) for a in rad for b in rad)
        check(f"{Sg}: su(2) x| R^8 with R^8 an irreducible su(2)-module: Casimir on R = (15/8) x Casimir on the adjoint "
              f"(j(j+1) = 15/4, spin 3/2)", onA and onR and cA != ZERO)
    # the 'axis' stratum: F abelian acting on 3 + 3' with six distinct real weights
    C = structure(witness(("a4", "b4", "a5", "b5")))
    xs = symbols("x")
    Svec = [ZERO] * 11
    for k, c in zip(range(6, 11), [1, 2, -3, 5, 7]):
        Svec[k] = kc(c)
    adS = [[sum((Svec[i] * C[i][j][k] for i in range(11)), ZERO) for j in range(6)] for k in range(6)]
    cp = DomainMatrix(adS, (6, 6), K).charpoly()
    cpc = [conj(c) for c in cp]
    p1 = sum((K.to_sympy(c) * xs ** (6 - i) for i, c in enumerate(cp)), 0)
    p2 = sum((K.to_sympy(c) * xs ** (6 - i) for i, c in enumerate(cpc)), 0)
    Nrm = Poly((p1 * p2).expand(), xs)
    rational = all(c.is_rational for c in Nrm.all_coeffs())
    NQ = Poly(Nrm.as_expr(), xs, domain=QQ) if rational else None
    sqf = rational and NQ.degree() == 12 and Poly(NQ.as_expr(), xs).gcd(NQ.diff(xs)).degree() == 0
    nreal = NQ.count_roots() if rational else -1
    fcomm = True
    for a in range(6, 11):
        for b in range(6, 11):
            fcomm &= all(x == ZERO for x in C[a][b])
    check("axis stratum {a4,b4,a5,b5}: 5 is abelian; ad S on 3 + 3' (S = (1,2,-3,5,7)) has 6 distinct real eigenvalues "
          "(norm polynomial over Q squarefree with 12 real roots, Sturm)", fcomm and sqf and nreal == 12, f"{nreal} real roots")
    trace0 = sum((adS[i][i] for i in range(6)), ZERO) == ZERO
    check("axis stratum: ad S is traceless on 3 + 3' (weights sum to 0) -> W = (traceless diagonal 6x6) x| R^6", trace0)

    print(f"time {time.time() - t0:.1f} s")
    if FAILED:
        print(f"FAILED: {len(FAILED)} check(s): " + "; ".join(FAILED))
        return 1
    print("RESULT (executed, exact over Q(sqrt5)): the A5-equivariant Lie brackets on V = 1+3+3'+5 form a 14-parameter "
          "family cut by 38 Jacobi quadrics; [V,V] lies in W = 3+3'+5 and z acts diagonally. On W the variety has exactly "
          "25 nonempty support strata and 29 torus orbits; the semisimple ones are su(3)+su(2) and sl(3,R)+su(2) on "
          "(3'+5)+3 and on (3+5)+3'. u(1)+su(2)+su(3) with the registry typing is exactly one orbit (and its mirror).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
