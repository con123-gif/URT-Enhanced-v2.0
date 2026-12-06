"""Lead review certificate for s4.face_hodge_complex_structure (P4.3).

Independent re-derivation: own icosahedron coordinates (cyclic permutations of (0, ±1, ±φ)), own faces, own symmetry
group (graph automorphisms with exact orientation in Q(√5)), own incidence projector; no import of cathedral_engine
or of the s4 certificate. Exact arithmetic: python-flint fmpq_mat; Q(√5) numbers as rational pairs (a, b) = a + b√5.
The structural parts (Corollaries 4 and 5, the 10 subalgebras) are re-derived by character theory and Cartan duality
in REVIEW.md; this script executes every numerical ingredient those arguments use. Exits non-zero on any failure.
"""
import sys
from fractions import Fraction as Fr
from itertools import combinations
from flint import fmpq_mat

FAIL = []
NCHK = [0]


def ok(c, msg):
    NCHK[0] += 1
    print(("PASS " if c else "FAIL ") + msg)
    if not c:
        FAIL.append(msg)


# ---- Q(sqrt5) as pairs -------------------------------------------------------------------------------------------
def add(x, y): return (x[0] + y[0], x[1] + y[1])
def sub(x, y): return (x[0] - y[0], x[1] - y[1])
def mul(x, y): return (x[0] * y[0] + 5 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])
def sgn(x):
    a, b = x
    if a == 0 and b == 0: return 0
    if a >= 0 and b >= 0: return 1
    if a <= 0 and b <= 0: return -1
    # opposite signs: compare a^2 and 5 b^2
    return (1 if a > 0 else -1) if a * a > 5 * b * b else (1 if b > 0 else -1)

Z, ONE = (Fr(0), Fr(0)), (Fr(1), Fr(0))
PHI = (Fr(1, 2), Fr(1, 2))
def neg(x): return (-x[0], -x[1])

base = []
for s1 in (1, -1):
    for s2 in (1, -1):
        p = (Z, ONE if s1 > 0 else neg(ONE), PHI if s2 > 0 else neg(PHI))
        base.append(p)
V = []
for p in base:
    for k in range(3):
        V.append(tuple(p[(i - k) % 3] for i in range(3)))
ok(len(V) == 12, "R0: 12 vertices")

def dot(u, v): return add(add(mul(u[0], v[0]), mul(u[1], v[1])), mul(u[2], v[2]))
def cross(u, v): return (sub(mul(u[1], v[2]), mul(u[2], v[1])), sub(mul(u[2], v[0]), mul(u[0], v[2])), sub(mul(u[0], v[1]), mul(u[1], v[0])))
def vadd(u, v): return tuple(add(a, b) for a, b in zip(u, v))

d2 = {(i, j): dot(sub3 := tuple(sub(a, b) for a, b in zip(V[i], V[j])), sub3) for i in range(12) for j in range(12)}
adj = [[i != j and d2[(i, j)] == (Fr(4), Fr(0)) for j in range(12)] for i in range(12)]
ok(all(sum(r) == 5 for r in adj), "R1: each vertex has 5 neighbours at squared distance 4")
F = [f for f in combinations(range(12), 3) if adj[f[0]][f[1]] and adj[f[1]][f[2]] and adj[f[0]][f[2]]]
ok(len(F) == 20, "R2: 20 triangular faces")
nF = 20

# ---- symmetry group: adjacency-preserving vertex permutations, orientation by exact determinant ----------------
def autos():
    out = []
    def bt(m):
        if len(m) == 12:
            out.append(tuple(m)); return
        i = len(m)
        for t in range(12):
            if t in m: continue
            if all(adj[i][j] == adj[t][m[j]] for j in range(i)):
                m.append(t); bt(m); m.pop()
    bt([]); return out
AUT = autos()
ok(len(AUT) == 120, "R3: |Aut(icosahedron graph)| = 120")
f0 = F[0]
def det3(a, b, c): return dot(a, cross(b, c))
d0 = sgn(det3(*[V[k] for k in f0]))
def detg(g): return sgn(det3(*[V[g[k]] for k in f0])) * d0
# linearity check: g extends to a linear isometry (Gram matrix preserved on all pairs)
ok(all(dot(V[g[i]], V[g[j]]) == dot(V[i], V[j]) for g in AUT[:120:7] for i in range(12) for j in range(12)),
   "R4: sampled automorphisms preserve every inner product v_i.v_j (they are isometries)")
fidx = {f: n for n, f in enumerate(F)}
def fperm(g): return [fidx[tuple(sorted(g[k] for k in f))] for f in F]
ROT = [g for g in AUT if detg(g) == 1]
ok(len(ROT) == 60, "R5: 60 proper rotations (A5)")

def permmat(p, n):
    M = fmpq_mat(n, n)
    for i, j in enumerate(p): M[j, i] = 1
    return M
def order(p):
    q, k = list(p), 1
    while q != list(range(len(p))): q = [p[x] for x in q]; k += 1
    return k

# ---- incidence, hidden projector --------------------------------------------------------------------------------
C = fmpq_mat(nF, 12)
for n, f in enumerate(F):
    for k in f: C[n, k] = 1
Pv = C * (C.transpose() * C).inv() * C.transpose()
I20 = fmpq_mat(nF, nF, [1 if i == j else 0 for i in range(nF) for j in range(nF)])
Ph = I20 - Pv
ok(Ph.rank() == 8, "R6: hidden projector Ph = 1 - C(C^T C)^-1 C^T has rank 8")

# character of A5 on the hidden 8 = chi_faces - chi_vertices (C is injective, equivariant)
chi4 = {1: 4, 2: 0, 3: 1, 5: -1}
good = True; norm = Fr(0)
for g in ROT:
    fp = fperm(g)
    chf = sum(1 for i in range(nF) if fp[i] == i); chv = sum(1 for i in range(12) if g[i] == i)
    ch = chf - chv
    good &= (ch == 2 * chi4[order(list(g))])
    norm += Fr(ch * ch, 60)
ok(good, "R7: character of A5 on the hidden 8 is 2*chi_4 on all 60 rotations (hidden 8 = 4 + 4)")
ok(norm == 4, "R8: <chi_h, chi_h> = 4, so dim End_A5(hidden 8) = 4 (real 4 is absolutely irreducible)")

# ---- W by the Q101 sign rule, from own coordinates ---------------------------------------------------------------
cent = [vadd(vadd(V[f[0]], V[f[1]]), V[f[2]]) for f in F]
W = fmpq_mat(nF, nF); O1 = [fmpq_mat(nF, nF) for _ in range(12)]; O2 = [fmpq_mat(nF, nF) for _ in range(12)]
for i in range(nF):
    for j in range(nF):
        com = set(F[i]) & set(F[j])
        if i == j or not com: continue
        nrm = cross(cent[i], cent[j]); tot = Z
        for k in com:
            y = dot(V[k], nrm); tot = add(tot, y)
            (O1 if len(com) == 2 else O2)[k][i, j] = sgn(y)
        W[i, j] = sgn(tot)
ok(W.transpose() == -W, "R9: W antisymmetric")
ok(W * W == -15 * Ph, "R10: W^2 = -15 Ph")
S2 = fmpq_mat(nF, nF)
for M in O2: S2 = S2 + M
S1 = fmpq_mat(nF, nF)
for M in O1: S1 = S1 + M
ok(S2 == W and S1 == fmpq_mat(nF, nF), "R11: W = sum of the 12 vertex pentagrams; sum of the pentagons = 0")
good = all((lambda P: P * W * P.transpose() == detg(g) * W)(permmat(fperm(g), nF)) for g in AUT)
ok(good, "R12: Pi_g W Pi_g^T = det(g) W for all 120 g in I_h")

L = fmpq_mat(nF, nF)
for i in range(nF):
    for j in range(nF):
        if i == j: L[i, j] = 3
        elif len(set(F[i]) & set(F[j])) == 2: L[i, j] = -1
P3 = Ph * (5 * I20 - L) / 2; P5 = Ph * (L - 3 * I20) / 2
ok(P3 * P3 == P3 and P5 * P5 == P5 and P3 + P5 == Ph and P3.rank() == 4 and P5.rank() == 4, "R13: P3, P5 rank-4 projectors, P3+P5 = Ph")
H = P3 - P5; S = W * H
ok(H * W == -(W * H) and S * S == 15 * Ph and H * H == Ph, "R14: H^2 = Ph, S^2 = 15 Ph, HW = -WH")
# Ph, H, S, W independent and A5-equivariant -> they span the 4-dim commutant (R8)
vecs = fmpq_mat(4, nF * nF, [x for M in (Ph, H, S, W) for x in M.entries()])
ok(vecs.rank() == 4, "R15: Ph, H, S, W linearly independent")
good = all((lambda P: all(P * M == M * P for M in (Ph, H, S)))(permmat(fperm(g), nF)) for g in ROT)
ok(good, "R16: Ph, H, S commute with all 60 rotations, so End_A5(hidden 8) = span{Ph, H, S, W}")
ok(Ph.transpose() == Ph and H.transpose() == H and S.transpose() == S, "R17: Ph, H, S symmetric; the antisymmetric commutant is the line RW")
# I_h: improper elements anticommute with W, and exchange nothing between 4_3/4_5 (P3, P5 commute with all 120)
good = all((lambda P: P * P3 == P3 * P and P * P5 == P5 * P)(permmat(fperm(g), nF)) for g in AUT)
ok(good, "R18: P3 and P5 commute with all 120 elements of I_h")

# ---- Generation 3: compressed pentagons / pentagrams -------------------------------------------------------------
def closure(gens, cap=40):
    basis = []
    def rk(ms): return fmpq_mat(len(ms), nF * nF, [x for M in ms for x in M.entries()]).rank() if ms else 0
    for g in gens:
        if rk(basis + [g]) > len(basis): basis.append(g)
    i = 0
    while i < len(basis):
        for j in range(i):
            c = basis[i] * basis[j] - basis[j] * basis[i]
            if rk(basis + [c]) > len(basis):
                basis.append(c)
                if len(basis) > cap: return basis
        i += 1
    return basis
c1 = [Ph * M * Ph for M in O1]; c2 = [Ph * M * Ph for M in O2]
def span(ms): return fmpq_mat(len(ms), nF * nF, [x for M in ms for x in M.entries()]).rank()
ok(span(c1) == 11 and span(c2) == 12, "R19: compressed pentagons span 11, pentagrams span 12")
ok(len(closure(c1)) == 28 and len(closure(c2)) == 28, "R20: each family generates a 28-dim algebra = so(hidden 8)")
jl = lambda X: (X - W * X * W / 15) / 2  # X - J X J over 2, J = W/sqrt15
ok(len(closure([jl(X) for X in c1])) == 15, "R21: J-linear parts of the pentagons generate a 15-dim algebra (su(4))")
ok(len(closure([jl(X) for X in c2])) == 16, "R22: J-linear parts of the pentagrams generate a 16-dim algebra (u(4))")
ok(all(jl(X) * W == W * jl(X) for X in c1 + c2), "R23: the J-linear parts commute with W")

print(f"{NCHK[0] - len(FAIL)}/{NCHK[0]} checks passed")
sys.exit(1 if FAIL else 0)
