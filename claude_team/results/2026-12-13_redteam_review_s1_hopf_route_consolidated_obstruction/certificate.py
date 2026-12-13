#!/usr/bin/env python3
"""Red-team review certificate: s1.hopf_route_consolidated_obstruction (P1.4), items 2-4 and the table's provenance.

Independent route. No s1 code is imported or run. Everything below is exact (integers, Z[phi], Fractions).

  A. Item 2, compact-torus axis. Own icosahedron in Z[phi]; own A5 = commutator subgroup of the graph automorphism
     group (order 120 -> 60); own 64 axis codes (transversals of the 6 antipodal pairs); own chi4-isotypic face
     projector Ph = (4/60) sum chi4(g) P_g. Orbits, stabilisers, vertex orbits, charge lattices, cap/anti-cap centres,
     indicator charges, the support of im U_h = im(M Ph), the eps-phase sets and their disjointness from the sheet
     phases. The hidden-8 phase set {0} by an orbit-size argument (K1). Cross-check: the engine's native A5 on codes
     and its P8 give the same orbit statistics and the same U_h support (second route, engine conventions).
  B. Item 3, cover axis. Exact dual lattices of L_d = {k in Z^12 : sum k = 0 mod d}, d | 6. Escapes A and B.
  C. Item 4, the C3 + C LEMMA. Exact support analysis of T sigma(t) = R_{z^{kt}} T over every sigma(1) of order
     dividing 10 (up to conjugacy) and every charge unit k, then the C condition (lambda_{-n} = conj lambda_n,
     mu_{-n} = conj mu_n).
  D. Provenance of the branch table: every cited constituent exists with its check id, and its review state is read.

Exits non-zero on the first failure. Prints what it proved.
"""
import os
import re
import sys
from fractions import Fraction as Fr
from functools import reduce
from itertools import product
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
RESULTS = os.path.join(ROOT, "claude_team", "results")
NCHECK = 0


def ok(cond, msg):
    global NCHECK
    NCHECK += 1
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)


# ============================================================ A. geometry, own construction
# Z[phi]: (a, b) = a + b*phi, phi^2 = phi + 1
def zsub(x, y): return (x[0] - y[0], x[1] - y[1])
def zadd(x, y): return (x[0] + y[0], x[1] + y[1])
def zmul(x, y): return (x[0] * y[0] + x[1] * y[1], x[0] * y[1] + x[1] * y[0] + x[1] * y[1])
def zneg(x): return (-x[0], -x[1])


ZERO = (0, 0)
V = []
for s1 in (1, -1):
    for s2 in (1, -1):
        t = (ZERO, (s1, 0), (0, s2))                      # (0, +-1, +-phi) and cyclic shifts
        for c in (t, (t[1], t[2], t[0]), (t[2], t[0], t[1])):
            if c not in V:
                V.append(c)
ok(len(V) == 12, "12 icosahedron vertices")


def sqd(u, v):
    s = ZERO
    for i in range(3):
        d = zsub(u[i], v[i]); s = zadd(s, zmul(d, d))
    return s


ADJ = [[sqd(V[i], V[j]) == (4, 0) for j in range(12)] for i in range(12)]
ok(all(sum(r) == 5 for r in ADJ) and sum(map(sum, ADJ)) == 60, "5-regular, 30 edges (exact, Z[phi])")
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
    e = tuple(range(n)); G = {e}; fr = [e]; gens = list(gens)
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
ok(len(IH) == 120 and ANTI in IH, "graph automorphism group has order 120 and contains the antipodal map")
COMMS = {comp(comp(a, b), comp(inv(a), inv(b))) for a in IH for b in IH}
A5 = sorted(closure(COMMS))
ok(len(A5) == 60 and ANTI not in A5, "A5 = [I_h, I_h], order 60, without the antipodal map")


def order(g):
    e = tuple(range(len(g))); k, x = 1, g
    while x != e:
        x = comp(x, g); k += 1
    return k


ORD = {g: order(g) for g in A5}
ok(sorted(__import__("collections").Counter(ORD.values()).items()) == [(1, 1), (2, 15), (3, 20), (5, 24)],
   "A5 class sizes 1, 15, 20, 24")
CHI4 = {1: 4, 2: 0, 3: 1, 5: -1}
ok(sum(CHI4[ORD[g]] ** 2 for g in A5) == 60, "chi4 is irreducible")
ok(sum(CHI4[ORD[comp(g, g)]] for g in A5) == 60, "chi4 has Frobenius-Schur indicator +1 (real type)")

# ---- the 64 axis codes
PAIRS = sorted({tuple(sorted((i, ANTI[i]))) for i in range(12)})
ok(len(PAIRS) == 6, "6 antipodal axes")
CODES = [frozenset(ch) for ch in product(*PAIRS)]
ok(len(set(CODES)) == 64, "64 axis codes (one vertex per axis)")
CIDX = {c: i for i, c in enumerate(CODES)}


def act(g, S): return frozenset(g[v] for v in S)


def orbits_on(G, pts, f):
    seen, out = set(), []
    for p in pts:
        if p in seen:
            continue
        o = {f(g, p) for g in G}
        seen |= o; out.append(o)
    return out


ORBS = orbits_on(A5, CODES, act)
ok(sorted(len(o) for o in ORBS) == [12, 12, 20, 20], "code orbits 12 + 12 + 20 + 20")


def stab(x): return [g for g in A5 if act(g, x) == x]


def vorbits(H): return sorted(len(o) for o in orbits_on(H, range(12), lambda g, v: g[v]))


C3CODES, CAPCODES = set(), set()
lattice = {}
for o in ORBS:
    for x in o:
        H = stab(x); vo = vorbits(H); lat = reduce(gcd, vo)
        if len(o) == 12:
            ok(len(H) == 5 and all(ORD[g] in (1, 5) for g in H), "12-orbit stabiliser is C5")
            ok(vo == [1, 1, 5, 5] and lat == 1, "C5 vertex orbits (1,1,5,5), charge lattice Z")
            fixed = [v for v in range(12) if all(g[v] == v for g in H)]
            ok(len(fixed) == 2 and ANTI[fixed[0]] == fixed[1], "C5 fixes exactly one antipodal pair")
            cen = [v for v in fixed if v in x]
            ok(len(cen) == 1, "the code holds exactly one of the pair (its centre)")
            CAPCODES.add(x)
        else:
            ok(len(H) == 3 and all(ORD[g] in (1, 3) for g in H), "20-orbit stabiliser is C3")
            ok(vo == [3, 3, 3, 3] and lat == 3, "C3 vertex orbits (3,3,3,3), charge lattice 3Z")
            ok(not any(all(g[v] == v for g in H) for v in range(12)), "a C3 fixes no vertex")
            C3CODES.add(x)
        lattice[x] = lat
# cap / anti-cap: the two 12-orbits are {c} u N(c) and {c} u N(-c)
kinds = []
for o in ORBS:
    if len(o) != 12:
        continue
    ks = set()
    for x in o:
        H = stab(x); c = [v for v in range(12) if all(g[v] == v for g in H) and v in x][0]
        ks.add("cap" if x == frozenset({c}) | NBR[c] else "anticap" if x == frozenset({c}) | NBR[ANTI[c]] else "?")
    kinds.append(ks)
ok(sorted(map(tuple, kinds)) == [("anticap",), ("cap",)], "the two 12-orbits are the caps and the anti-caps")

# ---- faces, the chi4-isotypic projector, U_h = M Ph / sqrt2
FACES = sorted({frozenset((i, j, k)) for i in range(12) for j in NBR[i] for k in NBR[i] & NBR[j]}, key=sorted)
ok(len(FACES) == 20, "20 faces")
FIDX = {f: i for i, f in enumerate(FACES)}
FPERM = {g: tuple(FIDX[act(g, f)] for f in FACES) for g in A5}
Ph = [[Fr(0)] * 20 for _ in range(20)]
for g in A5:
    w = Fr(4 * CHI4[ORD[g]], 60)
    if w:
        for b in range(20):
            Ph[FPERM[g][b]][b] += w


def mm(A, B):
    Bt = list(zip(*B))
    return [[sum((a * b for a, b in zip(r, c)), Fr(0)) for c in Bt] for r in A]


ok(mm(Ph, Ph) == Ph and sum(Ph[i][i] for i in range(20)) == 8, "Ph is a projector of rank 8 (chi4-isotypic, 2chi4)")
ok(all(Ph[i][j] == Ph[j][i] for i in range(20) for j in range(20)), "Ph symmetric")
M = [[Fr(int(f <= x)) for f in FACES] for x in CODES]
MtM = mm([list(r) for r in zip(*M)], M)
ok(mm(mm(Ph, MtM), Ph) == [[2 * v for v in r] for r in Ph], "Ph M^T M Ph = 2 Ph: U_h = M Ph/sqrt2 is isometric")
MPh = mm(M, Ph)
SUPP = {CODES[s] for s in range(64) if any(MPh[s])}
ok(SUPP == C3CODES and len(SUPP) == 40, "im U_h is supported exactly on the 40 C3-codes")
nf = {x: sum(f <= x for f in FACES) for x in CODES}
ok({x for x in CODES if nf[x] in (1, 4)} == C3CODES, "C3-codes = codes carrying 1 or 4 faces")
ok({nf[x] for x in CAPCODES} == {0, 5}, "caps carry 5 faces, anti-caps 0")
for x in CAPCODES:
    c = [v for v in x if all(g[v] == v for g in stab(x))][0]
    ok(nf[x] == (5 if x == frozenset({c}) | NBR[c] else 0 if x == frozenset({c}) | NBR[ANTI[c]] else -1),
       "each cap {c} u N(c) carries exactly 5 faces and each anti-cap {c} u N(-c) none")

# ---- gradings and eps-phases. eps = (2pi/12)(1,...,1): a weight w has phase (sum w)/12 mod 1.
def phases_of_lattice(step): return {Fr(step * m, 12) % 1 for m in range(12)}


SHEET = {n: Fr(n, 12) % 1 for n in (2, -2, 4, -4)}
ok([SHEET[n] for n in (2, -2, 4, -4)] == [Fr(1, 6), Fr(5, 6), Fr(1, 3), Fr(2, 3)],
   "sheet phases 1/6, 5/6, 1/3, 2/3 (integral c_n)")
ok(all(len(x) == 6 for x in CODES), "indicator grading: every code has charge 6")
P_ind = phases_of_lattice(6)
ok(P_ind == {Fr(0), Fr(1, 2)}, "indicator phase set {0, 1/2}")
P_c3 = phases_of_lattice(3)
ok(P_c3 == {Fr(0), Fr(1, 4), Fr(1, 2), Fr(3, 4)}, "C3-code phase set {0, 1/4, 1/2, 3/4}")
# attained: the covariant grading w(x) = indicator of the stabiliser-axis face contained in x (charge 3)
def axis_face(x):
    H = stab(x)
    for f in FACES:
        if f <= x and all(act(g, f) == f for g in H):
            return f
    return None


ok(all(axis_face(x) is not None for x in C3CODES), "every C3-code contains its axis face")
ok(all(axis_face(act(g, x)) == act(g, axis_face(x)) for g in A5 for x in C3CODES),
   "w(x) = 1_{axis face} is A5-covariant with charge 3 (phase 1/4 attained)")
P_cap = phases_of_lattice(1)
centre = {x: [v for v in x if all(g[v] == v for g in stab(x))][0] for x in CAPCODES}
ok(all(centre[act(g, x)] == g[centre[x]] for g in A5 for x in CAPCODES),
   "centre grading w(x) = e_c(x) is A5-covariant with charge 1 (caps reach every phase)")
ok(set(SHEET.values()) <= P_cap, "cap/anti-cap codes reach every sheet phase")
ok(not (set(SHEET.values()) & P_ind) and not (set(SHEET.values()) & P_c3), "indicator and C3 phases miss the sheets")
ok(all(lattice[x] == 3 for x in C3CODES), "any covariant code-monomial grading: C3-code charges lie in 3Z")

# ---- K1: hidden 8 alone, compact torus. A5-covariant torus action on H8 (x) C = 2 chi4.
# Possible A5-orbit sizes m <= 8 of weights in Z^12: stabilisers of order >= 8 are D5 (10), A4 (12), A5.
SUBS = set()
for a in A5:
    for b in A5:
        SUBS.add(frozenset(closure([a, b])))
big = [H for H in SUBS if len(H) >= 8]
ok(sorted(len(H) for H in big) == [10] * 6 + [12] * 5 + [60], "subgroups of order >= 8: 6 D5, 5 A4, A5")
sizes = set()
for H in big:
    vo = orbits_on(H, range(12), lambda g, v: g[v])
    if len(vo) == 1:
        continue                         # only constant fixed vectors: their stabiliser is A5 (orbit size 1)
    w = [0] * 12
    for v in vo[0]:
        w[v] = 1                         # a generic H-fixed weight (two orbits: distinct values)
    st = [g for g in A5 if all(w[g[i]] == w[i] for i in range(12))]
    ok(len(st) == len(H), "the D5-fixed weight has stabiliser exactly D5")
    sizes.add(60 // len(H))
ok(sizes == {6}, "non-trivial weight orbits of size <= 8 have size 6")
# fixed weights span an A5-subrep of 2 chi4: dim 0, 4 or 8; the rest is a sum of 6*d (orbits of size 6)
# an orbit of size m with weight spaces of dim d contributes m*d <= 8, so only m in {1, 6} occur
ok([f for f in (0, 4, 8) if (8 - f) % 6 == 0] == [8],
   "every weight on H8 is A5-fixed: w = a(1,...,1), eps acts by e^{2 pi i a} = 1 (phase set {0})")

# ---- K1-K3 for ANY F (polynomial or not, link-dressed or not): eps is diagonal, so it fixes every link weight
# e_i - e_j; if eps^m fixes the source and not sheet n, an eps-equivariant F_n satisfies F_n = eps^{mn}-phase * F_n.
ok(all(sum((int(t == i) - int(t == j)) for t in range(12)) == 0 for i in range(12) for j in range(12)),
   "eps acts trivially on every link variable (weights e_i - e_j)")
for name, step, m in (("hidden 8", 12, 1), ("indicator", 6, 2), ("C3-codes", 3, 4)):
    ok(all((Fr(m * step * a, 12) % 1) == 0 for a in range(12)), f"eps^{m} fixes the {name} source")
    ok(all((Fr(m * n, 12) % 1) != 0 for n in (2, -2, 4, -4)), f"eps^{m} acts non-trivially on every sheet ({name})")

# ---- second route: the engine's native A5 on codes and P8 (engine conventions)
sys.path.insert(0, ROOT)
try:
    from cathedral_engine.histories import a5_on_codes, uh_support, carrier_projectors
    E = a5_on_codes()
    eorb = orbits_on(E, range(64), lambda p, s: p[s])
    ok(sorted(len(o) for o in eorb) == [12, 12, 20, 20], "engine A5 on codes: orbits 12+12+20+20")
    e20 = set().union(*[o for o in eorb if len(o) == 20])
    P8 = carrier_projectors()["P8"]
    esupp = {s for s in range(64) if any(P8[s][t] != 0 for t in range(64))}
    ok(esupp == e20 == set(uh_support()), "engine: support of P8 = the two 20-orbits = uh_support()")
    ENGINE = "engine cross-check passed"
except ImportError as exc:  # pragma: no cover
    ENGINE = f"engine cross-check skipped ({exc})"

# ============================================================ B. covers (item 3)
def solve_inv(B):
    n = len(B); A = [list(map(Fr, r)) + [Fr(int(i == j)) for j in range(n)] for i, r in enumerate(B)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0); A[c], A[p] = A[p], A[c]
        pv = A[c][c]; A[c] = [v / pv for v in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]; A[r] = [a - f * b for a, b in zip(A[r], A[c])]
    return [r[n:] for r in A]


def in_dual_form(w, d):  # w in Z^12 + (1/d) Z (1,...,1)
    return all((w[i] - w[0]).denominator == 1 for i in range(12)) and (d * w[0]).denominator == 1


DUAL_OK = {}
for d in (1, 2, 3, 6):
    B = [[d if j == 0 else 0 for j in range(12)]] + [[(1 if j == i else -1 if j == 0 else 0) for j in range(12)]
                                                     for i in range(1, 12)]
    Bi = solve_inv(B)
    D = [list(r) for r in zip(*Bi)]                       # rows d_j with b_i . d_j = delta_ij
    ok(all(sum(B[i][k] * D[j][k] for k in range(12)) == int(i == j) for i in range(12) for j in range(12)),
       f"dual basis of L_{d}")
    ok(all(in_dual_form(r, d) for r in D), f"L_{d}* inside Z^12 + (1/{d})Z(1..1)")
    ones = [Fr(1, d)] * 12
    ok(all(sum(Fr(B[j][k]) * ones[k] for k in range(12)).denominator == 1 for j in range(12)),
       f"(1/{d})(1..1) in L_{d}* (so L_{d}* = Z^12 + (1/{d})Z(1..1))")
    L6 = [[6 if j == 0 else 0 for j in range(12)]] + [[(1 if j == i else -1 if j == 0 else 0) for j in range(12)]
                                                      for i in range(1, 12)]
    ok(all(sum(r) % d == 0 for r in L6), "Lambda_6 inside Lambda_d (inside Z^12) for d | 6")
    escA = all(in_dual_form([Fr(n * int(j == 0)) - Fr(n, 12) for j in range(12)], d) for n in (2, -2, 4, -4))
    escB = in_dual_form([Fr(1, 6)] * 12, d) and in_dual_form([Fr(-1, 6)] * 12, d)
    DUAL_OK[d] = (escA, escB)
# completeness of the list: k -> sum(k) mod 6 maps Z^12 onto Z/6 with kernel L_6, so the lattices between L_6 and
# Z^12 are the preimages of the subgroups dZ/6Z of Z/6, i.e. exactly L_d for d | 6.
ok({sum(r) % 6 for r in ([[int(t == i) for t in range(12)] for i in range(12)])} == {1}, "Z^12 -> Z/6 is onto")
ok([d for d in range(1, 7) if 6 % d == 0] == [1, 2, 3, 6], "subgroups of Z/6 <-> d in {1, 2, 3, 6}")
ok({d for d, (a, b) in DUAL_OK.items() if a} == {6} and {d for d, (a, b) in DUAL_OK.items() if b} == {6},
   "escapes A (all four sheets) and B are characters of R^12/Lambda_d only for d = 6")
ok(all(sum([Fr(n * int(j == 0)) - Fr(n, 12) for j in range(12)]) == 0 for n in (2, -2, 4, -4)),
   "escape A weights have eps-phase 0")
ok({d for d in (1, 2, 3, 6) if all(in_dual_form([Fr(n * int(j == 0)) - Fr(n, 12) for j in range(12)], d)
                                    for n in (4, -4))} == {3, 6}, "the |n| = 4 sheets alone already allow d = 3")
# reading note: escape B on the +-4 pair alone. A source of weight +-(1/3)(1,...,1) has eps-phase +-1/3, the phases of
# sheets +-4 (not of +-2); it is a character of R^12/Lambda_d iff d in {3, 6}.
ok({d for d in (1, 2, 3, 6) if in_dual_form([Fr(1, 3)] * 12, d) and in_dual_form([Fr(-1, 3)] * 12, d)} == {3, 6},
   "w = +-(1/3)(1..1) is a character of R^12/Lambda_d iff d in {3, 6}")
ok({Fr(12 * s, 3 * 12) % 1 for s in (1, -1)} == {SHEET[4], SHEET[-4]}
   and not ({Fr(12 * s, 3 * 12) % 1 for s in (1, -1)} & {SHEET[2], SHEET[-2]}),
   "the (1/3)-source phases are exactly the +-4 sheet phases and miss +-2")

# ============================================================ C. item 4: C3 + C confine a lift to one pair
# On H8 (x) C = C^2 (x) W (W = chi4, absolutely irreducible): Aut_A5 = GL2(C); Hom_A5(H8 (x) C, V_n^15) = (C^2)*.
# The 8 unknowns (lambda_n, mu_n) map bijectively onto the four row vectors t_n (P1.4f setting: 2 per sheet).
# C3: t_n S = zeta^{e_n} t_n with S = sigma(1), S^10 = 1 (diagonalisable), e_n = -n k mod 10.
# C: (lambda_{-n}, mu_{-n}) = conj(lambda_n, mu_n), so t_{-n} = 0 <=> t_n = 0 (support closed under n -> -n).
SHEETS = (2, -2, 4, -4)
for sgn in (1, -1):                                 # either orientation convention of R_z
    for k in range(10):
        ex = {n: (sgn * -n * k) % 10 for n in SHEETS}
        ok((len(set(ex.values())) == 4) == (k % 5 != 0), f"four distinct fibre eigenvalues iff k != 0,5 (k={k})")
        if k % 5 == 0:
            continue
        for a in range(10):
            for b in range(10):
                allowed = {n for n in SHEETS if ex[n] in (a, b)}    # sheets with a non-zero left eigenvector
                ok(len(allowed) <= 2, "C3 confines T to at most 2 sheets")
                # supports compatible with C: non-empty subsets of `allowed` closed under negation
                cands = []
                for m in range(1, 16):
                    s = {SHEETS[i] for i in range(4) if (m >> i) & 1}
                    if s <= allowed and s == {-n for n in s}:
                        cands.append(frozenset(s))
                ok(all(c in ({2, -2}, {4, -4}) for c in cands), "C3 + C: the support is exactly one pair")
                ok(frozenset({2}) not in cands, "a sheet-2-only lift (literal C3) is killed by C")

# ============================================================ D. provenance of the branch table
CITED = {
    "K1": "s1.hopf_central_element_c10", "K2": "s1.hopf_h64_weight_classes", "K4": "s1.hopf_h64_cap_degree1",
    "V1": "s1.hopf_fibre_star_c3", "V3a": "s1.hopf_general_lift_pc", "V3b": "s1.hopf_joined_c10_c12_c13",
    "V4": "s1.hopf_pc4_c_real_points", "V6a": "s1.hopf_c_product_compatibility",
    "V6b": "s1.hopf_c11_frame_section_scale",
}
ids = {}
for d in os.listdir(RESULTS):
    p = os.path.join(RESULTS, d, "check.toml")
    if os.path.exists(p):
        m = re.search(r'^id\s*=\s*"([^"]+)"', open(p, encoding="utf-8").read(), re.M)
        if m:
            ids[m.group(1)] = d
states = {}
for row, cid in CITED.items():
    ok(cid in ids, f"{row}: cited check {cid} exists")
    txt = open(os.path.join(RESULTS, ids[cid], "RESULT.md"), encoding="utf-8").read()
    m = re.search(r"^- Review:\s*([^\n]+)", txt, re.M)
    states[cid] = (m.group(1).strip() if m else "?")
n_pending = sum(1 for s in states.values() if s.lower().startswith("pending"))

print(f"PASS: {NCHECK} checks.")
print("A  item 2 re-derived (own A5 in Z[phi], own chi4 projector): orbits 12+12+20+20; C5 (1,1,5,5) lattice Z on caps")
print("   and anti-caps (centre = the fixed vertex in the code); C3 (3,3,3,3) lattice 3Z; im U_h = the 40 C3-codes;")
print("   phases: indicator {0,1/2}, C3-codes {0,1/4,1/2,3/4} (attained), caps all twelfths; sheets {1/6,5/6,1/3,2/3}.")
print("   K1: an A5-covariant compact-torus action on H8 = 2chi4 has only weights a(1,...,1): eps acts by 1.")
print("   K1-K3 for any F (polynomial or not, link-dressed or not): eps, eps^2, eps^4 fix the hidden 8, the indicator")
print("   and the C3-code sources and every link, and act non-trivially on every sheet.")
print(f"   {ENGINE}.")
print("B  item 3 re-derived: L_d* = Z^12 + (1/d)Z(1..1); escapes A and B are characters only for d = 6 "
      "(the |n| = 4 sheets alone allow d = 3).")
print("C  item 4 re-derived: for every sigma(1) of order | 10 and every k != 0,5 (both orientations), C3 allows <= 2")
print("   sheets and C3 + C leaves exactly one pair {+-2} or {+-4}; a sheet-2-only lift is killed by C.")
print(f"D  table provenance: {len(CITED)} cited constituents exist; review states: {n_pending} pending, "
      f"{len(CITED) - n_pending} other ({sorted(set(states.values()))}).")
