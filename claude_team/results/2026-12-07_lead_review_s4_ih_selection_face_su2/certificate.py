#!/usr/bin/env python3
"""Lead review certificate for s4.ih_selection_face_su2 (P4.3): independent re-derivation.

Independent of the author's code: no cathedral_engine, no python-flint. The icosahedron, its 60 rotations (as exact
vertex permutations found from the vertex set), the 20 faces, the antipodal inversion P, the vertex pentagons O1_k and
pentagrams O2_k, W = sum_k O2_k, Ph (rational, from the A5 character chi_4 by element orders), J-linear parts and the
centraliser z = so(span(1, C)) + u(4) are all rebuilt here. Arithmetic: sympy over Q(sqrt5) (exact) for every
statement; Lie closure mod p = 999983 (a different prime from the author's) with a structural upper bound.

The 7 su(2)'s are re-derived from scratch by solving the Lie-hom equations for x -> a f1(x) + b f2(x) + c f3(x)
in this certificate's own normalisation (counts and selections are normalisation-free).
Exits non-zero on the first failed check.
"""
import itertools
import sys
import time

import numpy as np
import sympy as sp

T0 = time.time()
CHECKS = []


def ok(cond, msg):
    if not cond:
        print("FAIL: " + msg)
        sys.exit(1)
    CHECKS.append(msg)
    print("ok  " + msg)


s5 = sp.sqrt(5)
phi = (1 + s5) / 2


def Z(M):
    return all(sp.expand(e) == 0 for e in M)


# ---------- geometry from scratch ----------
V = []
for s1, s2 in itertools.product([1, -1], repeat=2):
    for cyc in range(3):
        p = [0, s1, s2 * phi]
        V.append(sp.Matrix(p[-cyc:] + p[:-cyc]) if cyc else sp.Matrix(p))
Vn = np.array([[float(x) for x in v] for v in V])
ok(len(V) == 12, "12 icosahedron vertices (0, ±1, ±phi) cyclic")
D = np.linalg.norm(Vn[:, None] - Vn[None], axis=2)
edge = np.isclose(D, 2.0)
ok(all(edge[i].sum() == 5 for i in range(12)), "each vertex has 5 neighbours at distance 2")
F = sorted({tuple(sorted(t)) for t in itertools.combinations(range(12), 3)
            if edge[t[0], t[1]] and edge[t[1], t[2]] and edge[t[0], t[2]]})
ok(len(F) == 20, "20 triangular faces")
C = sp.Matrix([[sum(V[i][j] for i in f) for j in range(3)] for f in F])  # unnormalised centroids, 20x3
Cn = np.array([[float(x) for x in r] for r in C.tolist()])

# rotations: orthogonal maps sending (v0, v_a, v_b) of a face to any oriented face triple, det +1
rots = []
base = F[0]
Bm = Vn[list(base)].T
for f in F:
    for perm in itertools.permutations(f):
        R = Vn[list(perm)].T @ np.linalg.inv(Bm)
        if np.allclose(R @ R.T, np.eye(3)) and np.isclose(np.linalg.det(R), 1):
            img = Vn @ R.T
            vp = [int(np.argmin(np.linalg.norm(Vn - img[i], axis=1))) for i in range(12)]
            if np.allclose(Vn[vp], img):
                rots.append((R, tuple(vp)))
ok(len(rots) == 60 and len({r[1] for r in rots}) == 60, "60 proper rotations, as distinct vertex permutations")
fidx = {f: i for i, f in enumerate(F)}


def face_perm(vp):
    return [fidx[tuple(sorted(vp[i] for i in f))] for f in F]


def pmat(fp):
    M = sp.zeros(20)
    for i, j in enumerate(fp):
        M[j, i] = 1
    return M


Pg = [pmat(face_perm(vp)) for _, vp in rots]
anti = [int(np.argmin(np.linalg.norm(Vn + Vn[i], axis=1))) for i in range(12)]
P = pmat(face_perm(anti))
ok(P * P == sp.eye(20) and all(P[i, i] == 0 for i in range(20)), "P (inversion on faces) is a fixed-point-free involution")
ok(all(P * g == g * P for g in Pg), "P commutes with all 60 rotations")
ok(Z(P * C + C), "c_{Pf} = -c_f")


# element orders -> chi_4 (4, 0, 1, -1, -1) for orders (1, 2, 3, 5)
def order(vp):
    k, q = 1, vp
    while q != tuple(range(12)):
        q = tuple(vp[i] for i in q)
        k += 1
    return k


chi4 = {1: 4, 2: 0, 3: 1, 5: -1}
Ph = sp.zeros(20)
for (_, vp), g in zip(rots, Pg):
    Ph += chi4[order(vp)] * g
Ph = Ph * sp.Rational(4, 60)
ok(Ph * Ph == Ph and Ph.T == Ph and Ph.rank() == 8, "Ph (chi_4 isotypic projector, rational) is a rank-8 orthogonal projector")
ok(P * Ph * P == Ph, "P Ph P = Ph")


# pentagons / pentagrams around each vertex, ordered counter-clockwise seen from outside
def cyc_faces(k):
    fs = [i for i, f in enumerate(F) if k in f]
    v = Vn[k] / np.linalg.norm(Vn[k])
    a = np.cross(v, [0.3, 0.5, 0.7]); a /= np.linalg.norm(a)
    b = np.cross(v, a)
    ang = [np.arctan2(Cn[i] @ b, Cn[i] @ a) for i in fs]
    return [fs[i] for i in np.argsort(ang)]


def cyc_op(order_, step):
    M = sp.zeros(20)
    n = len(order_)
    for i in range(n):
        a, b = order_[i], order_[(i + step) % n]
        M[b, a] += 1
        M[a, b] -= 1
    return M


O1 = [cyc_op(cyc_faces(k), 1) for k in range(12)]
O2 = [cyc_op(cyc_faces(k), 2) for k in range(12)]
one = sp.ones(20, 1)
ok(all((O * one).is_zero_matrix and O.T == -O for O in O1 + O2), "O1_k, O2_k antisymmetric and kill constants")
ok(all(P * O1[k] * P == -O1[anti[k]] and P * O2[k] * P == -O2[anti[k]] for k in range(12)),
   "P O_k P = -O_{k'} (k' antipode), pentagons and pentagrams")
W = sp.zeros(20)
for O in O2:
    W += O
ok(all(g * W == W * g for g in Pg), "W = sum O2_k commutes with A5")
ok(P * W * P == -W, "P W P = -W (W is I_h-odd)")
ok(W * Ph == W and W * W == -15 * Ph, "W lives on the hidden 8 and W^2 = -15 Ph, so J = W/sqrt15")

# ---------- f1, f2, f3 and z ----------
s = sp.expand((C.T * C)[0, 0])
ok(Z(C.T * C - s * sp.eye(3)), "C^T C = s I (C spans an A5 3-summand)")
sinv = sp.expand(sp.radsimp(1 / s))
ok(sp.expand(sinv * s) == 1, f"s = {s}, 1/s = {sinv} in Q(sqrt5)")
Ms = []
for g in Pg:
    M = sp.expand(C.T * g * C * sinv)
    Ms.append(M)
ok(all(Z(g * C - C * M) for g, M in zip(Pg, Ms)), "g C = C M_g for all 60 rotations (span C is A5-stable)")


def cross(x):
    return sp.Matrix([[0, -x[2], x[1]], [x[2], 0, -x[0]], [-x[1], x[0], 0]])


E = [sp.Matrix([1, 0, 0]), sp.Matrix([0, 1, 0]), sp.Matrix([0, 0, 1])]


def f1(x):
    return sp.expand(C * cross(x) * C.T * sinv)


def f2(x):
    u = C * x
    return u * one.T - one * u.T


def jlin(Mx):
    return sp.expand((Mx - W * Mx * W / 15) / 2)  # (Z - JZJ)/2 with J = W/sqrt15


def NP(x):
    M = sp.zeros(20)
    for k in range(12):
        M += (x.dot(V[k])) * O1[k]
    return M


def NQ(x):
    M = sp.zeros(20)
    for k in range(12):
        M += (x.dot(V[k])) * O2[k]
    return M


def f3(x):
    return jlin(Ph * NP(x) * Ph)


F1 = [f1(e) for e in E]; F2 = [f2(e) for e in E]; F3 = [f3(e) for e in E]
ok(all(not Z(M) for M in F3), "f3 = J-linear part of Ph N_P Ph is non-zero")
gen = [i for i, (_, vp) in enumerate(rots) if order(vp) in (2, 3, 5)]
i2 = next(i for i in gen if order(rots[i][1]) == 2)
i5 = next(i for i in gen if order(rots[i][1]) == 5 and order(tuple(rots[i2][1][j] for j in rots[i][1])) == 3)
for gi in (i2, i5):
    g, M = Pg[gi], Ms[gi]
    for X in (f1, f2, f3):
        ok(all(Z(g * X(E[j]) * g.T - sum((M[k, j] * X(E[k]) for k in range(3)), sp.zeros(20))) for j in range(3)),
           f"{X.__name__} is equivariant under the rotation of order {order(rots[gi][1])}")
ok(True, "rotations of orders 2 and 5 with product of order 3 generate A5 (presentation <2,3,5>), so f1, f2, f3 are A5-equivariant")
ok(all(Z(X * W - W * X) for X in F1 + F2 + F3), "f1, f2, f3 commute with W")
ok(all(Z(P * X * P - X) for X in F1 + F3) and all(Z(P * X * P + X) for X in F2), "P f1 P = f1, P f2 P = -f2, P f3 P = f3")
ok(all(Z(X * one) for X in F1 + F3) and all(not Z(X * one) for X in F2), "f1, f3 kill constants; f2 moves them")


def br(A, B):
    return sp.expand(A * B - B * A)


def coeff(M, B):
    """scalar t with M = t B (checked)."""
    idx = next(i for i in range(400) if sp.expand(B[i]) != 0)
    t = sp.expand(sp.radsimp(M[idx] / B[idx]))
    return t if Z(M - t * B) else None


# structure constants on e1, e2 -> e3
al = coeff(br(F1[0], F1[1]), F1[2]); be = coeff(br(F1[0], F2[1]), F2[2])
ga = coeff(br(F2[0], F2[1]), F1[2]); mu = coeff(br(F3[0], F3[1]), F3[2])
ok(None not in (al, be, ga, mu), "[f1,f1]=al f1, [f1,f2]=be f2, [f2,f2]=ga f1, [f3,f3]=mu f3 (e1,e2 -> e3)")
ok(all(Z(br(A, B)) for A in F1 + F2 for B in F3), "f3 commutes with f1, f2 (disjoint supports)")
print("   al, be, ga, mu =", al, be, ga, mu)

# Lie-hom equations for phi = a f1 + b f2 + c f3:  a^2 al + b^2 ga = a ; 2ab be = b ; c^2 mu = c
a, b, c = sp.symbols("a b c")
sols = sp.solve([a**2 * al + b**2 * ga - a, 2 * a * b * be - b, c**2 * mu - c], [a, b, c], dict=True)
sols = [d for d in sols if any(sp.simplify(d[v]) != 0 for v in (a, b, c))]
real = [d for d in sols if all(sp.simplify(sp.im(d[v])) == 0 for v in (a, b, c))]
ok(len(sols) == 7 and len(real) == 7, "exactly 7 non-zero A5-equivariant Lie-hom images in <f1,f2,f3> (all real)")


def phi_(d, x):
    return d[a] * f1(x) + d[b] * f2(x) + d[c] * f3(x)


for d in sols:  # full bracket check on all pairs
    Ph_ = [phi_(d, e) for e in E]
    good = all(Z(br(Ph_[i], Ph_[j]) - phi_(d, E[i].cross(E[j]))) for i in range(3) for j in range(3))
    ok(good, f"Lie hom check on all 9 pairs for (a,b,c) = ({d[a]}, {d[b]}, {d[c]})")
stable = [d for d in sols if sp.simplify(d[b]) == 0]
ok(len(stable) == 3, "exactly 3 of the 7 are I_h-stable (b = 0, since P f2 P = -f2 and images are distinct)")
chiral = [d for d in sols if sp.simplify(d[b]) != 0]
ok(len(chiral) == 4 and all(any(sp.simplify(e[b] + d[b]) == 0 and sp.simplify(e[a] - d[a]) == 0
                                and sp.simplify(e[c] - d[c]) == 0 for e in chiral) for d in chiral),
   "the other 4 form 2 P-swapped pairs b <-> -b")
ok(all(all(Z(phi_(d, e) * one) for e in E) == (sp.simplify(d[b]) == 0) for d in sols),
   "an su(2) of the 7 kills constants iff b = 0 (iff I_h-stable)")

# ---------- projections onto z and (VC) ----------
Q4 = one * one.T / 20 + C * C.T * sinv


def proj_z(M):
    return sp.expand(Q4 * M * Q4 + jlin(Ph * M * Ph))


ok(Z(proj_z(F1[0]) - F1[0]) and Z(proj_z(F2[1]) - F2[1]) and Z(proj_z(F3[2]) - F3[2]), "proj_z fixes f1, f2, f3")
res = {}
for name, N in (("N_P", NP), ("N_Q", NQ)):
    Nz = [proj_z(N(e)) for e in E]
    # decompose Nz(e) = x f1 + y f2 + w f3 on the so(V4) and u(4) blocks
    x_, y_, w_ = sp.symbols("x_ y_ w_")
    eqs = list(sp.expand(Nz[0] - (x_ * F1[0] + y_ * F2[0] + w_ * F3[0])))
    sol = sp.solve([e for e in eqs if e != 0], [x_, y_, w_], dict=True)
    ok(len(sol) == 1, f"proj_z {name}(e1) lies in <f1,f2,f3>(e1)")
    co = {k: sp.nsimplify(sp.simplify(v), [s5]) for k, v in sol[0].items()}
    ok(all(Z(Nz[i] - (co[x_] * F1[i] + co[y_] * F2[i] + co[w_] * F3[i])) for i in range(3)),
       f"proj_z {name} = ({co[x_]}) f1 + ({co[y_]}) f2 + ({co[w_]}) f3 on all of R^3")
    ok(co[y_] == 0 and co[x_] != 0 and co[w_] != 0, f"proj_z {name} has no f2 part and both f1, f3 parts non-zero")
    # subalgebra directions in <f1,f3>: a(a al - 1)... image of a f1 + c f3 closed iff (a^2 al, c^2 mu) || (a, c)
    A_, Cc = co[x_], co[w_]
    ok(sp.simplify(A_ * Cc * (A_ * al - Cc * mu)) != 0, f"proj_z {name} is not a subalgebra direction")
    res[name] = (Nz, [N(e) for e in E])

for name, (Nz, Nf) in res.items():
    vc_proj = [d for d in sols if all(Z(br(phi_(d, E[i]), Nz[j]) -
                                         sum(((E[i].cross(E[j]))[k] * Nz[k] for k in range(3)), sp.zeros(20)))
                                       for i in range(3) for j in range(3))]
    vc_full = [d for d in sols if all(Z(br(phi_(d, E[i]), Nf[j]) - sum(((E[i].cross(E[j]))[k] * Nf[k] for k in range(3)), sp.zeros(20)))
                                      for i in range(3) for j in range(3))]
    ok(len(vc_full) == 0, f"(VC) on the full {name}: no su(2) of the 7")
    ok(len(vc_proj) == 1 and vc_proj[0][b] == 0 and vc_proj[0][a] != 0 and vc_proj[0][c] != 0,
       f"(VC) on proj_z {name}: exactly one su(2), the diagonal (a,b,c) = ({vc_proj[0][a]}, 0, {vc_proj[0][c]})")
    ok(sp.simplify(vc_proj[0][a] * al - 1) == 0 and sp.simplify(vc_proj[0][c] * mu - 1) == 0,
       f"  it is a = 1/al, c = 1/mu: the diagonal f1/al + f3/mu ({name})")

# ---------- Lie{O1}, Lie{O2}, Lie{both} mod p ----------
p = 999983
iu = np.triu_indices(20, 1)


def tovec(M):
    return np.array(M, dtype=np.int64)[iu] % p


def closure(gens):
    basis, piv = [], []
    def reduce(v):
        v = v.copy() % p
        for bv, pv in zip(basis, piv):
            if v[pv]:
                v = (v - v[pv] * bv) % p
        return v
    def add(M):
        v = reduce(tovec(M))
        nz = np.nonzero(v)[0]
        if len(nz) == 0:
            return False
        pv = nz[0]
        v = (v * pow(int(v[pv]), p - 2, p)) % p
        for i in range(len(basis)):
            if basis[i][pv]:
                basis[i] = (basis[i] - basis[i][pv] * v) % p
        basis.append(v); piv.append(pv); mats.append(M % p)
        return True
    mats = []
    G = [np.array(g, dtype=np.int64) for g in gens]
    for g in G:
        add(g)
    i = 0
    while i < len(mats):
        for g in G:
            add((mats[i] @ g - g @ mats[i]) % p)
        i += 1
    return len(basis)


for name, gens in (("pentagons", O1), ("pentagrams", O2), ("both", O1 + O2)):
    dmn = closure(gens)
    ok(dmn == 171, f"Lie{{{name}}} has dimension >= 171 mod {p}; all kill 1 and are antisymmetric, so = so(1^perp) = so(19)")

print(f"PASS {len(CHECKS)} checks, {time.time() - T0:.1f} s")
