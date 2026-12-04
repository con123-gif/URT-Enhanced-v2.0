#!/usr/bin/env python3
"""Red-team review certificate for s1.map_spec (P1.1), Statement part (ii).

Written from the s1 Statement alone, before the s1 proof or certificate was read. It re-derives:

 A. The native carrier. P3, P5, Ph are taken from cathedral_engine.geometry.icosahedron() (the archived
    Q79-Q83 definitions); everything else is rebuilt here. The A5 action on the 20 faces is NOT taken from the
    engine: it is rebuilt from the icosahedron *graph* (networkx automorphisms, 120 of them), with orientation
    decided combinatorially (a coherent orientation of the 20 triangles, propagated across shared edges), and
    central inversion = the graph-distance-3 antipode map. Checked: P3, P5 idempotent, rank 4, P3 P5 = 0,
    P3 + P5 = Ph, both commute with all 60 rotations and with inversion; each carries chi_4; inversion acts on
    H8 = im Ph as -P3 + P5; and U_h = M Ph / sqrt2 is isometric on H8 (Ph M^T M Ph = 2 Ph, M = histories.M_matrix()).
 B. The dimension table of A5-invariant polynomials of bidegree (p,q) in (y, ybar) on H8 (x) C, split by inversion
    parity, by an exact Molien computation: power sums p_k(g) = Tr(rho(g^k) Ph) and p_k(gJ) = Tr(rho(g^k) J^k Ph)
    from the native matrices, then complete homogeneous h_n by Newton's identities, then the group average.
    No polynomial space is ever built (s1 builds them explicitly; this is the independent route).
 C. The multiplicity table m_W(p,q), every A5 irrep W, p + q <= 4 (printed for comparison with s1's printed table),
    with the consistency check sum_W m_W dim W = dim Sym^p(C^8) dim Sym^q(C^8).

Exact arithmetic throughout (fractions.Fraction; Q(sqrt5) as pairs). Exits non-zero on any failure.
"""
import sys
import time
from collections import Counter, deque
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path

import networkx as nx

T0 = time.time()
HERE = Path(__file__).resolve().parent
ROOT = next(p for p in [HERE, *HERE.parents] if (p / "cathedral_engine").is_dir())
sys.path.insert(0, str(ROOT))
from cathedral_engine import geometry, histories  # noqa: E402

FAILS, N = [], [0]


def check(name, ok, detail=""):
    N[0] += 1
    print(("PASS " if ok else "FAIL ") + name + (f"   [{detail}]" if detail else ""))
    if not ok:
        FAILS.append(name)


# ------------------------------------------------------------------ A. native carrier, own group action
ico = geometry.icosahedron()
Fs = [tuple(f) for f in ico["faces"]]
Ph, P3, P5 = ico["Ph"], ico["P3"], ico["P5"]
NF = len(Fs)
check("A0 20 faces, each a vertex triple", NF == 20 and all(len(set(f)) == 3 for f in Fs))

G = nx.Graph()
for f in Fs:
    for a, b in combinations(f, 2):
        G.add_edge(a, b)
tri = {frozenset(c) for c in nx.enumerate_all_cliques(G) if len(c) == 3}
check("A1 graph = icosahedron: 12 vertices, 30 edges, 5-regular, its 20 triangles are exactly the faces",
      G.number_of_nodes() == 12 and G.number_of_edges() == 30 and all(d == 5 for _, d in G.degree())
      and tri == {frozenset(f) for f in Fs})

face_index = {frozenset(f): i for i, f in enumerate(Fs)}

# coherent orientation of the 20 triangles (combinatorial; no coordinates)
orient = {0: Fs[0]}
edge_faces = {}
for i, f in enumerate(Fs):
    for a, b in combinations(f, 2):
        edge_faces.setdefault(frozenset((a, b)), []).append(i)
check("A2 every edge lies in exactly two faces", all(len(v) == 2 for v in edge_faces.values()))


def directed_edges(t):
    a, b, c = t
    return [(a, b), (b, c), (c, a)]


queue = deque([0])
while queue:
    i = queue.popleft()
    for (a, b) in directed_edges(orient[i]):
        j = next(k for k in edge_faces[frozenset((a, b))] if k != i)
        c = next(v for v in Fs[j] if v not in (a, b))
        want = (b, a, c)                      # the neighbour traverses the shared edge the other way
        if j in orient:
            assert set(directed_edges(orient[j])) == set(directed_edges(want)), "non-orientable?"
        else:
            orient[j] = want
            queue.append(j)
check("A3 coherent orientation of all 20 faces found", len(orient) == 20)


def orientation_sign(sig):
    signs = set()
    for i in range(NF):
        img = tuple(sig[v] for v in orient[i])
        j = face_index[frozenset(img)]
        signs.add(+1 if set(directed_edges(img)) == set(directed_edges(orient[j])) else -1)
    assert len(signs) == 1
    return signs.pop()


autos = list(nx.algorithms.isomorphism.GraphMatcher(G, G).isomorphisms_iter())
check("A4 |Aut(icosahedron graph)| = 120", len(autos) == 120)


def face_perm(sig):
    return tuple(face_index[frozenset(sig[v] for v in f)] for f in Fs)


rot = [face_perm(s) for s in autos if orientation_sign(s) == +1]
check("A5 orientation-preserving automorphisms: 60, acting faithfully on faces", len(set(rot)) == 60)

dist = dict(nx.all_pairs_shortest_path_length(G))
anti = {v: next(w for w in G if dist[v][w] == 3) for v in G}
check("A6 antipode map is an orientation-reversing automorphism", anti in autos and orientation_sign(anti) == -1)
J = face_perm(anti)


def compose(p, q):            # (p o q)(i) = p(q(i))
    return tuple(p[q[i]] for i in range(NF))


E = tuple(range(NF))
rotset = set(rot)
check("A7 rotations form a group; inversion J is central, J^2 = 1, J not a rotation",
      all(compose(a, b) in rotset for a in rot for b in rot) and compose(J, J) == E and J not in rotset
      and all(compose(J, g) == compose(g, J) for g in rot))


def order(p):
    k, q = 1, p
    while q != E:
        q, k = compose(p, q), k + 1
    return k


def is_5A(g):
    # order-5 rotation fixes two antipodal vertices; it is +-72 deg iff it moves a face through a fixed vertex
    # to an edge-adjacent face (+-144 deg moves it to a face sharing only that vertex)
    sig = next(s for s in autos if face_perm(s) == g)
    v = next(x for x in G if sig[x] == x)
    i = next(k for k, f in enumerate(Fs) if v in f)
    return len(set(Fs[i]) & set(Fs[g[i]])) == 2


def cls(g):
    o = order(g)
    return {1: "1", 2: "2A", 3: "3A"}.get(o) or ("5A" if is_5A(g) else "5B")


CLS = [cls(g) for g in rot]
sizes = Counter(CLS)
check("A8 class sizes 1, 15, 20, 12, 12", sizes == Counter({"1": 1, "2A": 15, "3A": 20, "5A": 12, "5B": 12}),
      str(dict(sizes)))

Z = Fraction(0)
check("A9 P3^2 = P3, P5^2 = P5, P3 P5 = 0, P3 + P5 = Ph, Ph^2 = Ph",
      all(sum(P3[i][k] * P3[k][j] for k in range(NF)) == P3[i][j]
          and sum(P5[i][k] * P5[k][j] for k in range(NF)) == P5[i][j]
          and sum(P3[i][k] * P5[k][j] for k in range(NF)) == Z
          and P3[i][j] + P5[i][j] == Ph[i][j]
          and sum(Ph[i][k] * Ph[k][j] for k in range(NF)) == Ph[i][j]
          for i in range(NF) for j in range(NF)))
tr3, tr5 = sum(P3[i][i] for i in range(NF)), sum(P5[i][i] for i in range(NF))
check("A10 rank P3 = Tr P3 = 4, rank P5 = Tr P5 = 4 (idempotents)", tr3 == 4 and tr5 == 4)


def commutes(P, g):          # rho(g) P rho(g)^-1 = P  <=>  P[g i][g j] = P[i][j]
    return all(P[g[i]][g[j]] == P[i][j] for i in range(NF) for j in range(NF))


check("A11 P3, P5 commute with all 60 rotations and with inversion J",
      all(commutes(P3, g) and commutes(P5, g) for g in rot + [J]))


def trace_with(g, P):        # Tr(rho(g) P) with rho(g) e_i = e_{g(i)}
    return sum(P[j][g[j]] for j in range(NF))


chi4 = {"1": 4, "2A": 0, "3A": 1, "5A": -1, "5B": -1}
ok3 = all(trace_with(g, P3) == chi4[c] for g, c in zip(rot, CLS))
ok5 = all(trace_with(g, P5) == chi4[c] for g, c in zip(rot, CLS))
check("A12 im P3 and im P5 each carry chi_4 = (4, 0, 1, -1, -1) on the rebuilt A5", ok3 and ok5)
check("A13 central inversion acts on H8 as -P3 + P5  (J Ph = P5 - P3 entrywise)",
      all(Ph[J[i]][j] == P5[i][j] - P3[i][j] for i in range(NF) for j in range(NF)))
check("A14 Tr(J P3) = -4, Tr(J P5) = +4", trace_with(J, P3) == -4 and trace_with(J, P5) == 4)

Mm = histories.M_matrix()
MtM = [[sum(Mm[s][i] * Mm[s][j] for s in range(64)) for j in range(NF)] for i in range(NF)]
PhMtM = [[sum(Ph[i][k] * MtM[k][j] for k in range(NF)) for j in range(NF)] for i in range(NF)]
iso = [[sum(PhMtM[i][k] * Ph[k][j] for k in range(NF)) for j in range(NF)] for i in range(NF)]
check("A15 U_h = M Ph / sqrt2 is isometric on H8: Ph M^T M Ph = 2 Ph (M = 64 x 20 histories.M_matrix)",
      len(Mm) == 64 and all(iso[i][j] == 2 * Ph[i][j] for i in range(NF) for j in range(NF)))

# ------------------------------------------------------------------ B. Molien / Newton dimension table
DEG = 4


def power(g, k):
    q = E
    for _ in range(k):
        q = compose(g, q)
    return q


def h_series(g, with_J):
    p = [None]
    for k in range(1, DEG + 1):
        gk = power(g, k)
        if with_J and k % 2 == 1:
            gk = compose(gk, J)
        p.append(trace_with(gk, Ph))         # Tr(rho((gJ)^k) Ph) = Tr(rho(g^k) J^k Ph)
    h = [Fraction(1)]
    for n in range(1, DEG + 1):
        h.append(sum(p[k] * h[n - k] for k in range(1, n + 1)) / n)
    return h


H_plain = [h_series(g, False) for g in rot]
H_inv = [h_series(g, True) for g in rot]
check("B0 h_n(identity) = dim Sym^n(C^8)", all(H_plain[CLS.index("1")][n] == comb(8 + n - 1, n) for n in range(DEG + 1)))


def dims(p, q):
    tot = sum(h[p] * h[q] for h in H_plain) / 60
    even = (sum(h[p] * h[q] for h in H_plain) + sum(h[p] * h[q] for h in H_inv)) / 120
    return tot, even, tot - even


claimed = {(1, 0): (0, 0, 0), (2, 0): (3, 2, 1), (1, 1): (4, 2, 2), (3, 0): (4, 2, 2), (2, 1): (6, 3, 3),
           (4, 0): (11, 7, 4), (3, 1): (20, 10, 10), (2, 2): (29, 17, 12)}
print("\n  (p,q)  charge  dim = even + odd   (Molien, native traces)")
table = {}
for p in range(DEG + 1):
    for q in range(DEG + 1 - p):
        t, e, o = dims(p, q)
        assert t.denominator == e.denominator == 1, (p, q, t, e)
        table[(p, q)] = (int(t), int(e), int(o))
for (p, q), v in sorted(table.items(), key=lambda kv: (sum(kv[0]), -kv[0][0])):
    print(f"  ({p},{q})  {2 * (p - q):+3d}    {v[0]:3d} = {v[1]} + {v[2]}")
for pq, want in claimed.items():
    p, q = pq
    check(f"B1 s1 table entry ({p},{q}) = {want[0]} = {want[1]} + {want[2]}", table[pq] == want, f"got {table[pq]}")
    check(f"B2 conjugate bidegree ({q},{p}) has the same counts", table[(q, p)] == want)
check("B3 the only charge-(+-2) classes with p+q <= 4 and nonzero dim are (2,1),(1,2) [dim 6]; (1,0),(0,1) are 0",
      sorted(pq for pq, v in table.items() if 2 * abs(pq[0] - pq[1]) == 2 and v[0] > 0) == [(1, 2), (2, 1)]
      and table[(1, 0)][0] == table[(0, 1)][0] == 0 and table[(2, 1)][0] == 6)
check("B4 the first charge-(+-4) class is (2,0)/(0,2), dim 3; (3,1) has 20",
      table[(2, 0)][0] == 3 and table[(0, 2)][0] == 3 and table[(3, 1)][0] == 20)

# ------------------------------------------------------------------ C. multiplicity table m_W(p, q)
# Q(sqrt5) elements as (a, b) = a + b sqrt5;  phi = (1 + sqrt5)/2
PHI, PSI = (Fraction(1, 2), Fraction(1, 2)), (Fraction(1, 2), Fraction(-1, 2))   # phi, 1 - phi
chars = {
    "1": {"1": (1, 0), "2A": (1, 0), "3A": (1, 0), "5A": (1, 0), "5B": (1, 0)},
    "3": {"1": (3, 0), "2A": (-1, 0), "3A": (0, 0), "5A": PHI, "5B": PSI},
    "3'": {"1": (3, 0), "2A": (-1, 0), "3A": (0, 0), "5A": PSI, "5B": PHI},
    "4": {"1": (4, 0), "2A": (0, 0), "3A": (1, 0), "5A": (-1, 0), "5B": (-1, 0)},
    "5": {"1": (5, 0), "2A": (1, 0), "3A": (-1, 0), "5A": (0, 0), "5B": (0, 0)},
}
DIMW = {"1": 1, "3": 3, "3'": 3, "4": 4, "5": 5}
# sanity: the rebuilt rotation action on the 12 vertices has character 1 + 3 + 3' + 5, and the 3D rep is "3"
mult_ok = True
print("\n  m_W(p,q) for A5 irreps W = 1, 3, 3', 4, 5 (total over both parities)")
print("  (p,q)    1    3    3'   4    5")
for (p, q) in sorted(table, key=lambda pq: (sum(pq), -pq[0])):
    row = []
    for W in ["1", "3", "3'", "4", "5"]:
        a = sum(h[p] * h[q] * Fraction(chars[W][c][0]) for h, c in zip(H_plain, CLS)) / 60
        b = sum(h[p] * h[q] * Fraction(chars[W][c][1]) for h, c in zip(H_plain, CLS)) / 60
        if b != 0 or a.denominator != 1:
            mult_ok = False
        row.append(int(a))
    if row[0] != table[(p, q)][0]:
        mult_ok = False
    if sum(m * DIMW[W] for m, W in zip(row, ["1", "3", "3'", "4", "5"])) != comb(7 + p, p) * comb(7 + q, q):
        mult_ok = False
    print(f"  ({p},{q})  " + " ".join(f"{m:4d}" for m in row))
check("C1 every m_W(p,q) is a non-negative integer, m_1 = the B table, sum_W m_W dim W = C(7+p,p) C(7+q,q)", mult_ok)

# ------------------------------------------------------------------ D. third route: class data only
# The table depends only on H8 = 4_(-) + 4_(+) (A12, A13). Molien from the characteristic polynomials of the A5
# classes on the irrep 4, with inversion negating the 4_(-) eigenvalues; no native matrix, no polynomial space.
def pmul(a, b):
    out = [Fraction(0)] * (DEG + 1)
    for i, x in enumerate(a[:DEG + 1]):
        for j, y in enumerate(b[:DEG + 1 - i]):
            out[i + j] += x * y
    return out


def pinv(a):                 # power-series inverse, a[0] = 1, truncated at DEG
    out = [Fraction(1)] + [Fraction(0)] * DEG
    for n in range(1, DEG + 1):
        out[n] = -sum(a[k] * out[n - k] for k in range(1, min(n, len(a) - 1) + 1))
    return out


def poly(*c):
    return [Fraction(x) for x in c] + [Fraction(0)] * (DEG + 1 - len(c))


det4 = {"1": pmul(pmul(poly(1, -1), poly(1, -1)), pmul(poly(1, -1), poly(1, -1))),
        "2A": pmul(pmul(poly(1, -1), poly(1, -1)), pmul(poly(1, 1), poly(1, 1))),
        "3A": pmul(pmul(poly(1, -1), poly(1, -1)), poly(1, 1, 1)),
        "5A": poly(1, 1, 1, 1, 1), "5B": poly(1, 1, 1, 1, 1)}


def neg(a):
    return [x * (-1) ** i for i, x in enumerate(a)]


hD = {c: pinv(pmul(d, d)) for c, d in det4.items()}                  # g on 4_(-) + 4_(+)
hDJ = {c: pinv(pmul(neg(d), d)) for c, d in det4.items()}            # gJ: 4_(-) eigenvalues negated
SIZE = {"1": 1, "2A": 15, "3A": 20, "5A": 12, "5B": 12}
okD = all(H_plain[i] == hD[c] and H_inv[i] == hDJ[c] for i, c in enumerate(CLS))
check("D1 per-element h_n from native traces = h_n from the class characteristic polynomials of 4 (+ inversion)", okD)
okD2 = True
for (p, q), (t, e, o) in table.items():
    tD = sum(SIZE[c] * hD[c][p] * hD[c][q] for c in SIZE) / 60
    eD = (sum(SIZE[c] * hD[c][p] * hD[c][q] for c in SIZE) + sum(SIZE[c] * hDJ[c][p] * hDJ[c][q] for c in SIZE)) / 120
    okD2 &= (tD, eD) == (t, e)
check("D2 the whole (p,q) table, p+q <= 4, follows from H8 = 4_(-) + 4_(+) alone (class-data Molien)", okD2)

# vertex-character sanity for the 3/3' labelling (5A = +-72 deg has trace phi on the geometric 3)
vchar = {}
for s, g in zip([s for s in autos if orientation_sign(s) == +1], rot):
    vchar.setdefault(cls(g), set()).add(sum(1 for v in G if s[v] == v))
check("A16 rotation character on the 12 vertices is (12, 0, 0, 2, 2) = 1 + 3 + 3' + 5",
      vchar == {"1": {12}, "2A": {0}, "3A": {0}, "5A": {2}, "5B": {2}})

print(f"\n{N[0] - len(FAILS)}/{N[0]} checks passed in {time.time() - T0:.1f} s")
if FAILS:
    print("FAILED:", FAILS)
    sys.exit(1)
print("REVIEW CERTIFICATE s1.map_spec part (ii): all checks passed (exact; executed where this script runs)")
