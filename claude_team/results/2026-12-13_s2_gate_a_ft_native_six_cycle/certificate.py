#!/usr/bin/env python3
"""s2.gate_a_ft_native_six_cycle: does the Hopf 2I carrier or the 24-clock supply an odd six-cycle on the axes?

FT (s2.gate_a_frame_rule, Theorem 5) says the digit rotation rho, carried to the six five-fold axes by the dictionary
order pi, normalises A5: pi rho pi^-1 is one of the 20 six-cycles of N_S6(A5) = PGL(2,5), none of them in A5.
A native object "supplies the six-cycle" if it determines, without reference to D, a permutation of the six axes
that is such a six-cycle. Exact throughout: integers over Z[phi]/2 for the icosians, index tables, numpy only for
integer index gathers.

  Part 1  2I exactly (120 icosians), its six C10 subgroups = the six axes, A = Inn(2I) on them, the frame total T,
          N = Stab_S6(T) = N_S6(A) (order 120): 20 six-cycles, none in A; T0 on the digits; the engine cross-check.
  Part 2  the Hopf carrier: all 14400 isometries q -> a q b, a conj(q) b of the 600-cell; the 72 great decagons,
          the 12 Hopf fibrations (6 left, 6 right); every axis permutation induced through any fibration lies in A.
  Part 3  the arithmetic (outer) class: Aut(2I) (120); on the axes it is exactly N; the 60 outer automorphisms give
          N minus A (10 of type 2^3, 20 six-cycles, 30 of type 4.1^2); none is an isometry; the coordinatewise Galois
          conjugation made into an automorphism by a signed coordinate permutation.
  Part 4  the 24-clock: the permutation symmetries of the charge-2 Wilson clock on Z24 are exactly the 24
          translations; on digit positions they give <rho>; on the axes only through D, and then
          pi rho pi^-1 in N iff pi^-1 T = T0 (circular).
  Part 5  T0's two order classes: they are exchanged by the one-digit shift pi -> pi o rho.
--negative-control adds one outer automorphism to the Hopf isometry group (part 2 must then fail).
"""
import sys
import time
from collections import Counter
from itertools import permutations, product
from pathlib import Path

import numpy as np

T_START = time.time()
NEG = "--negative-control" in sys.argv
NOK = [0]
FAILS = []


def check(cond, msg):
    if cond:
        NOK[0] += 1
        print("  ok   " + msg)
    else:
        FAILS.append(msg)
        print("  FAIL " + msg)


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

# ---------------------------------------------------------------- exact Z[phi]/2 arithmetic
# a field element (p, q) means (p + q*phi)/2 with p, q integers; phi^2 = phi + 1.
ZERO, HALF, ONE = (0, 0), (1, 0), (2, 0)
PHI_H = (0, 1)        # phi/2
IPHI_H = (-1, 1)      # (phi - 1)/2 = phi^-1/2


def _m4(x, y):        # numerator of x*y at scale 4
    p, q = x
    r, s = y
    return p * r + q * s, p * s + q * r + q * s


def _comb(terms):
    A = B = 0
    for sg, x, y in terms:
        u, v = _m4(x, y)
        A += sg * u
        B += sg * v
    assert A % 2 == 0 and B % 2 == 0, "left Z[phi]/2"
    return A // 2, B // 2


def qmul(X, Y):
    a1, b1, c1, d1 = X
    a2, b2, c2, d2 = Y
    return (_comb([(1, a1, a2), (-1, b1, b2), (-1, c1, c2), (-1, d1, d2)]),
            _comb([(1, a1, b2), (1, b1, a2), (1, c1, d2), (-1, d1, c2)]),
            _comb([(1, a1, c2), (-1, b1, d2), (1, c1, a2), (1, d1, b2)]),
            _comb([(1, a1, d2), (1, b1, c2), (-1, c1, b2), (1, d1, a2)]))


def qconj(X):
    a, b, c, d = X
    return (a, (-b[0], -b[1]), (-c[0], -c[1]), (-d[0], -d[1]))


def galois(x):        # phi -> 1 - phi on (p + q phi)/2
    p, q = x
    return (p + q, -q)


def parity(p):
    s, seen = 0, set()
    for i in range(len(p)):
        if i in seen:
            continue
        j, L = i, 0
        while j not in seen:
            seen.add(j)
            j = p[j]
            L += 1
        s += L - 1
    return s % 2


# ---------------------------------------------------------------- permutation helpers (tuples on range(n))
def pcomp(p, q):      # p o q
    return tuple(p[i] for i in q)


def pinv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def ctype(p):
    seen, cyc = set(), []
    for i in range(len(p)):
        if i in seen:
            continue
        j, L = i, 0
        while j not in seen:
            seen.add(j)
            j = p[j]
            L += 1
        cyc.append(L)
    return tuple(sorted(cyc, reverse=True))


def closure(gens):
    n = len(next(iter(gens)))
    G = {tuple(range(n))}
    frontier = list(G)
    while frontier:
        new = []
        for g in frontier:
            for s in gens:
                h = pcomp(s, g)
                if h not in G:
                    G.add(h)
                    new.append(h)
        frontier = new
    return G


# ================================================================ Part 1
print("Part 1: 2I exactly, the six axes, A, the frame total T and N = N_S6(A)")
units = []
for pos in range(4):
    for sg in (1, -1):
        v = [ZERO] * 4
        v[pos] = (2 * sg, 0)
        units.append(tuple(v))
for sgn in product((1, -1), repeat=4):
    units.append(tuple((s, 0) for s in sgn))
even4 = [p for p in permutations(range(4)) if parity(p) == 0]
for perm in even4:
    for s1, s2, s3 in product((1, -1), repeat=3):
        vals = [ZERO, (s1, 0), (-s2, s2), (0, s3)]        # (0, 1/2, phi^-1/2, phi/2) with signs
        v = [None] * 4
        for k in range(4):
            v[perm[k]] = vals[k]
        units.append(tuple(v))
IDX = {u: i for i, u in enumerate(units)}
n = len(units)
check(n == 120 and len(IDX) == 120, "2I: 8 + 16 + 96 = 120 distinct icosians (even permutations of (0, 1, 1/phi, phi)/2)")
MUL = [[IDX.get(qmul(x, y), -1) for y in units] for x in units]
check(all(MUL[i][j] >= 0 for i in range(n) for j in range(n)), "closed under the Hamilton product (exact, Z[phi]/2)")
E = IDX[(ONE, ZERO, ZERO, ZERO)]
INV = [IDX[qconj(u)] for u in units]
check(all(MUL[i][INV[i]] == E for i in range(n)), "conj(q) = q^-1 on all 120 (unit norm)")


def order(i):
    k, x = 1, i
    while x != E:
        x = MUL[x][i]
        k += 1
    return k


ORD = [order(i) for i in range(n)]
check(Counter(ORD) == Counter({1: 1, 2: 1, 3: 20, 4: 30, 5: 24, 6: 20, 10: 24}),
      f"element orders {dict(sorted(Counter(ORD).items()))} (the binary icosahedral group)")


def powers(i):
    S, x = [E], i
    while x != E:
        S.append(x)
        x = MUL[x][i]
    return frozenset(S)


SUBS = sorted({powers(i) for i in range(n) if ORD[i] == 10}, key=lambda S: sorted(S))
SUBIDX = {S: k for k, S in enumerate(SUBS)}
check(len(SUBS) == 6 and all(len(S) == 10 for S in SUBS), "six C10 subgroups: the six five-fold axes")


def conj_axes(g):     # axis permutation of x -> g x g^-1
    return tuple(SUBIDX[frozenset(MUL[MUL[g][x]][INV[g]] for x in S)] for S in SUBS)


INNER = {g: conj_axes(g) for g in range(n)}
A = set(INNER.values())
check(len(A) == 60 and all(parity(a) == 0 for a in A), "A = Inn(2I) on the axes: 60 even permutations")
check(Counter(ctype(a) for a in A) == Counter({(1,) * 6: 1, (2, 2, 1, 1): 15, (3, 3): 20, (5, 1): 24}),
      "A has cycle types 1, 2^2.1^2 (15), 3^2 (20), 5.1 (24): no element of order 6")
invol = [a for a in A if ctype(a) == (2, 2, 1, 1)]
V4s = set()
for x in invol:
    for y in invol:
        if x != y and pcomp(x, y) == pcomp(y, x):
            V4s.add(frozenset({x, y, pcomp(x, y), tuple(range(6))}))
check(len(V4s) == 5, "A has 5 Klein four-subgroups (the five octahedral frames)")
FRAMES = []
for V in V4s:
    syn = frozenset(frozenset(i for i in range(6) if v[i] == i) for v in V if v != tuple(range(6)))
    FRAMES.append(syn)
T = frozenset(FRAMES)
duads = [d for syn in T for d in syn]
check(all(len(s) == 3 and all(len(d) == 2 for d in s) for s in T) and len(set(duads)) == 15,
      "each frame is a syntheme (fixed pairs of its V4); the five form a synthematic total T (15 duads, once each)")


def act_total(p, TT):
    return frozenset(frozenset(frozenset(p[x] for x in d) for d in s) for s in TT)


S6 = list(permutations(range(6)))
N = {p for p in S6 if act_total(p, T) == T}
NORM = {p for p in S6 if {pcomp(pcomp(p, a), pinv(p)) for a in A} == A}
check(len(N) == 120 and N == NORM, "N := Stab_S6(T) = N_S6(A), order 120 (PGL(2,5))")
SIX_N = {p for p in N if ctype(p) == (6,)}
ODD = N - A
check(len(SIX_N) == 20 and not (SIX_N & A), "N has exactly 20 six-cycles, none in A")
ODD_TYPES = Counter(ctype(p) for p in ODD)
check(ODD_TYPES == Counter({(2, 2, 2): 10, (6,): 20, (4, 1, 1): 30}),
      f"the odd coset N minus A: {dict(ODD_TYPES)}")
RHO = (1, 2, 3, 4, 5, 0)                      # digit rotation j -> j + 1
TOTALS = {act_total(pinv(p), T) for p in S6}  # pulled-back totals pi^-1 T on the digits
T0 = [t for t in TOTALS if act_total(RHO, t) == t]
want_T0 = frozenset(frozenset(frozenset(map(int, d)) for d in syn.split("|")) for syn in
                    ["01|23|45", "02|14|35", "03|15|24", "04|13|25", "05|12|34"])
check(len(TOTALS) == 6 and len(T0) == 1 and T0[0] == want_T0,
      "six totals on the digits; exactly one is rho-invariant, T0 = 01|23|45 02|14|35 03|15|24 04|13|25 05|12|34")
T0 = T0[0]
try:
    from cathedral_engine.histories import a5_axis_actions
    ENG = {a for a, _ in a5_axis_actions()}
    conjugators = [b for b in S6 if {pcomp(pcomp(b, a), pinv(b)) for a in A} == ENG]
    check(len(ENG) == 60 and len(conjugators) == 120,
          "cross-check: the engine's A5 on its six axes is S6-conjugate to A (120 conjugating bijections = |N|)")
    BETA = conjugators[0]                    # 2I axis k -> engine axis BETA[k]
except Exception as exc:                      # pragma: no cover
    check(False, f"engine cross-check could not run: {exc!r}")
    BETA = None

# ================================================================ Part 2
print("Part 2: the Hopf 2I carrier: every isometry of the 600-cell, through its 12 Hopf fibrations")
M = np.array(MUL, dtype=np.int64)
INVA = np.array(INV, dtype=np.int64)
# f_{a,b}(q) = a q b  and  a conj(q) b, as permutations of the 120 vertices
AQ = M                                                     # AQ[a, q] = a q
F_lr = M[AQ[:, None, :], np.arange(n)[None, :, None]]      # F_lr[a, b, q] = (a q) b
F_c = F_lr[:, :, INVA]                                     # a conj(q) b
ISO = np.unique(np.concatenate([F_lr.reshape(-1, n), F_c.reshape(-1, n)]), axis=0)
check(ISO.shape[0] == 14400, f"q -> a q b and q -> a conj(q) b give {ISO.shape[0]} distinct maps (|W(H4)| = 14400)")
RE_EDGE = PHI_H                                            # Re(p conj q) = phi/2 on an edge
ADJ = np.array([[units[MUL[p][INV[q]]][0] == RE_EDGE for q in range(n)] for p in range(n)])
U, V = np.nonzero(ADJ)
check(ADJ.sum() == 1440 and (ADJ.sum(axis=1) == 12).all(), "600-cell graph: 720 edges, every vertex of degree 12")
check(bool(ADJ[ISO[:, U], ISO[:, V]].all()), "all 14400 maps preserve the edge set (isometries of the 600-cell)")
check(int((ISO[:, E] == E).sum()) == 120, "the stabiliser of the vertex 1 has order 120 (I_h on its icosahedral link)")
# the 72 great decagons
LEFT = {}
RIGHT = {}
for k, S in enumerate(SUBS):
    for g in range(n):
        LEFT.setdefault(frozenset(MUL[g][x] for x in S), k)
        RIGHT.setdefault(frozenset(MUL[x][g] for x in S), k)
DECS = sorted(set(LEFT) | set(RIGHT), key=lambda d: sorted(d))
check(len(LEFT) == 72 and set(LEFT) == set(RIGHT) and len(DECS) == 72,
      "72 great decagons: the left cosets of the six C10 = the right cosets; each lies in one left and one right fibration")
DIDX = {d: i for i, d in enumerate(DECS)}
DL = np.array([LEFT[d] for d in DECS])                    # left fibration (axis) label of each decagon
DR = np.array([RIGHT[d] for d in DECS])
PAIR = -np.ones((n, n), dtype=np.int64)                    # decagon through two consecutive points
REP = []
for i, d in enumerate(DECS):
    x0 = min(d)
    nb = [y for y in d if ADJ[x0, y]]
    REP.append((x0, nb[0]))
    for x in d:
        for y in d:
            if x != y and ADJ[x, y]:
                PAIR[x, y] = i
R0 = np.array([r[0] for r in REP])
R1 = np.array([r[1] for r in REP])


def axis_actions(perms):
    """For each isometry: images of the 12 fibrations and the induced axis permutations."""
    img = PAIR[perms[:, R0], perms[:, R1]]                 # (m, 72) image decagon of each decagon
    assert (img >= 0).all()
    found = set()
    side_ok = True
    for row in img:
        for fam, lab in (("L", DL), ("R", DR)):
            imgs = {}
            for k in range(6):
                ds = row[lab == k]
                l_lab, r_lab = set(DL[ds]), set(DR[ds])
                if len(l_lab) == 1:
                    imgs[k] = ("L", l_lab.pop())
                elif len(r_lab) == 1:
                    imgs[k] = ("R", r_lab.pop())
                else:
                    side_ok = False
            sides = {s for s, _ in imgs.values()}
            if len(imgs) != 6 or len(sides) != 1:
                side_ok = False
                continue
            found.add(tuple(imgs[k][1] for k in range(6)))
    return found, side_ok


ISO_TEST = ISO
if NEG:
    # an outer automorphism of 2I (as a vertex permutation); Part 3 shows it is not an isometry
    sw = None
    for perm in permutations(range(4)):
        for sg in product((1, -1), repeat=4):
            img = []
            for u in units:
                g = tuple(galois(x) for x in u)
                w = tuple((sg[k] * g[perm[k]][0], sg[k] * g[perm[k]][1]) for k in range(4))
                img.append(IDX.get(w, -1))
            if -1 not in img and len(set(img)) == 120 and all(
                    img[MUL[x][y]] == MUL[img[x]][img[y]] for x in range(n) for y in range(n)):
                sw = img
                break
        if sw:
            break
    ISO_TEST = np.vstack([ISO, np.array([sw])])
try:
    HOPF_AXIS, SIDE_OK = axis_actions(ISO_TEST)
except AssertionError:
    HOPF_AXIS, SIDE_OK = {(0, 1, 2, 3, 4, 5), ("not an isometry",)}, False
check(SIDE_OK, "every isometry maps each Hopf fibration onto a Hopf fibration (12 = 6 left + 6 right)")
check(HOPF_AXIS == A,
      f"the axis permutations induced through the fibrations are exactly A ({len(HOPF_AXIS)} elements): "
      "no odd permutation, no six-cycle")
# one fixed Hopf fibration (the left fibration of C10_0), the Q55-type carrier: fibres -> base -> axes
fib0 = np.empty(n, dtype=np.int64)
cos0 = sorted({frozenset(MUL[g][x] for x in SUBS[0]) for g in range(n)}, key=lambda d: sorted(d))
for f, d in enumerate(cos0):
    for x in d:
        fib0[x] = f
base_axis = [SUBIDX[frozenset(MUL[MUL[min(d)][x]][INV[min(d)]] for x in SUBS[0])] for d in cos0]
check(Counter(base_axis) == Counter({k: 2 for k in range(6)}),
      "one Hopf fibration: 12 fibres over the 12 base points, two (antipodal) over each axis")
order_ = np.argsort(fib0, kind="stable")
FF = fib0[ISO[:, order_]].reshape(ISO.shape[0], 12, 10)
STAB = ISO[(FF.min(axis=2) == FF.max(axis=2)).all(axis=1)]
base_perms = set()
for P in STAB:
    imgf = [int(fib0[P[min(d)]]) for d in cos0]
    pa = {}
    for f in range(12):
        pa.setdefault(base_axis[f], set()).add(base_axis[imgf[f]])
    assert all(len(v) == 1 for v in pa.values())
    base_perms.add(tuple(pa[k].pop() for k in range(6)))
check(STAB.shape[0] == 1200 and base_perms == A,
      "its stabiliser (1200 isometries) acts on the six base axes exactly by A")
NC0 = [b for b in range(n) if frozenset(MUL[MUL[b][x]][INV[b]] for x in SUBS[0]) == SUBS[0]]
form = {tuple(MUL[MUL[a][x]][b] for x in range(n)) for a in range(n) for b in NC0}
check(len(NC0) == 20 and form == {tuple(r) for r in STAB.tolist()},
      "the stabiliser is exactly {q -> a q b : a in 2I, b in N(C10_0)}, |N(C10_0)| = 20 (no orientation-reversing map)")

# ================================================================ Part 3
print("Part 3: the outer class: Aut(2I), the Galois conjugation, and the odd coset on the axes")
gs = next(i for i in range(n) if ORD[i] == 4)
gt = None
for j in range(n):
    if ORD[j] == 6:
        seen = {E}
        fr = [E]
        while fr:
            nw = []
            for x in fr:
                for y in (MUL[x][gs], MUL[x][j]):
                    if y not in seen:
                        seen.add(y)
                        nw.append(y)
            fr = nw
        if len(seen) == 120:
            gt = j
            break
# BFS words from E through right multiplication by gs, gt
parent = {E: None}
orderbfs = [E]
for x in orderbfs:
    for gen, tag in ((gs, 0), (gt, 1)):
        y = MUL[x][gen]
        if y not in parent:
            parent[y] = (x, tag)
            orderbfs.append(y)
AUT = []
for s2 in (i for i in range(n) if ORD[i] == 4):
    for t2 in (i for i in range(n) if ORD[i] == 6):
        f = {E: E}
        for x in orderbfs[1:]:
            px, tag = parent[x]
            f[x] = MUL[f[px]][s2 if tag == 0 else t2]
        if len(set(f.values())) != 120:
            continue
        if all(f[MUL[x][gs]] == MUL[f[x]][s2] and f[MUL[x][gt]] == MUL[f[x]][t2] for x in range(n)):
            AUT.append(tuple(f[x] for x in range(n)))
check(len(AUT) == 120, "Aut(2I) has 120 elements (brute force over generator images, homomorphism checked)")


def aut_axes(fp):
    return tuple(SUBIDX[frozenset(fp[x] for x in S)] for S in SUBS)


INN_AUT = {tuple(MUL[MUL[g][x]][INV[g]] for x in range(n)) for g in range(n)}
AUT_AX = {fp: aut_axes(fp) for fp in AUT}
check(len(INN_AUT) == 60 and INN_AUT <= set(AUT), "60 inner automorphisms (2I/{+-1} = A5)")
check(set(AUT_AX.values()) == N and len(set(AUT_AX.values())) == 120,
      "Aut(2I) acts faithfully on the six axes with image exactly N = PGL(2,5)")
OUTER = [fp for fp in AUT if fp not in INN_AUT]
OUT_TYPES = Counter(ctype(AUT_AX[fp]) for fp in OUTER)
check(OUT_TYPES == Counter({(2, 2, 2): 10, (6,): 20, (4, 1, 1): 30}),
      "the 60 outer automorphisms give the odd coset: 10 of type 2^3, 20 six-cycles, 30 of type 4.1^2")
iso_set = {tuple(r) for r in ISO.tolist()}
check(all(fp in iso_set for fp in INN_AUT) and not any(fp in iso_set for fp in OUTER),
      "every inner automorphism is one of the 14400 isometries; no outer automorphism is")
check(all(not bool(ADJ[np.array(fp)[U], np.array(fp)[V]].all()) for fp in OUTER),
      "direct edge test: each of the 60 outer automorphisms sends some 600-cell edge to a non-edge")
SIX_AUT = [fp for fp in OUTER if ctype(AUT_AX[fp]) == (6,)]
cls = {frozenset(pcomp(pcomp(a, AUT_AX[fp]), pinv(a)) for a in A) for fp in SIX_AUT}
check(len(cls) == 1, "the 20 six-cycles form a single A-conjugacy class")
# the coordinatewise Galois conjugation phi -> 1 - phi
GAL = [tuple(galois(x) for x in u) for u in units]
check(len({g for g in GAL if g in IDX}) == 24 and any(g not in IDX for g in GAL),
      "the coordinatewise Galois map does not preserve 2I (it fixes the 24 Hurwitz units, moves the 96 off 2I)")
gal_auts = []
n_set = n_hom = n_anti = 0
for perm in permutations(range(4)):
    for sg in product((1, -1), repeat=4):
        img = []
        for g in GAL:
            w = tuple((sg[k] * g[perm[k]][0], sg[k] * g[perm[k]][1]) for k in range(4))
            img.append(IDX.get(w, -1))
        if -1 in img or len(set(img)) != 120:
            continue
        n_set += 1
        hom = all(img[MUL[x][y]] == MUL[img[x]][img[y]] for x in range(n) for y in range(n))
        anti = all(img[MUL[x][y]] == MUL[img[y]][img[x]] for x in range(n) for y in range(n))
        n_hom += hom
        n_anti += anti and not hom
        if anti and not hom:
            img = [INV[v] for v in img]                    # compose with inversion: an automorphism
            hom = True
        if hom:
            gal_auts.append((perm, sg, tuple(img)))
gal_types = Counter(ctype(aut_axes(fp)) for _, _, fp in gal_auts)
print(f"     Galois then a signed coordinate permutation: {n_set} of 384 preserve 2I as a set; "
      f"{n_hom} are automorphisms, {n_anti} anti-automorphisms, the rest neither")
check(n_set == 192 and n_hom + n_anti == 24 and len(gal_auts) == 24,
      "Galois then a signed coordinate permutation: 192 of the 384 preserve 2I as a set, and exactly 24 of those "
      "are automorphisms or anti-automorphisms")
check(all(fp in set(OUTER) for _, _, fp in gal_auts),
      "each of the 24 (anti-automorphisms composed with inversion) is an outer automorphism of 2I")
print(f"     their axis cycle types: {dict(gal_types)}")
check(set(gal_types) <= {(2, 2, 2), (4, 1, 1)},
      "none of the coordinate-frame Galois automorphisms is a six-cycle on the axes (types 2^3 and 4.1^2 only)")
gal_ax = {aut_axes(fp) for _, _, fp in gal_auts}
gal_inv = {p for p in gal_ax if ctype(p) == (2, 2, 2)}
print(f"     distinct axis permutations among them: {len(gal_ax)} ({len(gal_inv)} of type 2^3)")


def ppow(p, k):
    r = tuple(range(len(p)))
    for _ in range(k):
        r = pcomp(p, r)
    return r


fact_ok = all(ctype(ppow(c, 3)) == (2, 2, 2) and ppow(c, 3) not in A and ppow(c, 4) in A
              and ctype(ppow(c, 4)) == (3, 3) and pcomp(ppow(c, 3), ppow(c, 4)) == c
              and pcomp(ppow(c, 3), ppow(c, 4)) == pcomp(ppow(c, 4), ppow(c, 3)) for c in SIX_N)
check(fact_ok, "every six-cycle c of N is c^3 . c^4: an odd involution of type 2^3 times a commuting order-3 rotation in A")
ODD_INV = [p for p in ODD if ctype(p) == (2, 2, 2)]
pairs = []
for tau in ODD_INV:
    g3 = [g for g in A if ctype(g) == (3, 3) and pcomp(tau, g) == pcomp(g, tau)]
    pairs.append((tau, g3, {pcomp(tau, g) for g in g3}))
check(len(ODD_INV) == 10 and all(len(g3) == 2 and all(ctype(c) == (6,) for c in cs) for _, g3, cs in pairs)
      and {frozenset(cs) for _, _, cs in pairs} == {frozenset({c, pinv(c)}) for c in SIX_N},
      "each of the 10 odd involutions commutes with exactly 2 order-3 elements of A; tau.g gives a six-cycle and its "
      "inverse, and the 10 involutions give the 10 pairs {c, c^-1}: an odd involution fixes the six-cycle up to orientation")

# ================================================================ Part 4
print("Part 4: the 24-clock: the charge-2 Wilson clock on Z24 and its permutation symmetries")
q = 2
two_q_over_phi2 = (4 * q, -2 * q)       # 2q/phi^2 = 2q(2 - phi) as a + b*phi
check(two_q_over_phi2[1] != 0,
      "q theta / pi = 2q/phi^2 = 8 - 4 phi is irrational, so lambda = e^{i q theta} is not real (lambda != conj lambda)")
NC = 24
LCOEF = {}
for t in range(NC):
    LCOEF[(t, t)] = "2"
    LCOEF[(t, (t + 1) % NC)] = "-lam"           # L = 2 - lam S - conj(lam) S^-1 (formal, exact labels)
    LCOEF[((t + 1) % NC, t)] = "-lambar"
cands = [tuple((a + e * t) % NC for t in range(NC)) for a in range(NC) for e in (1, -1)]
supp = {(i, j) for (i, j) in LCOEF if i != j}
aut_cycle = [P for P in cands if {(P[i], P[j]) for (i, j) in supp} == supp]
check(len(set(aut_cycle)) == 48,
      "the support of L is the 24-cycle; its graph automorphisms (fixed by the images of 0 and 1) are the 48 of D24")
sym_L = [P for P in aut_cycle if all(LCOEF[(P[i], P[j])] == c for (i, j), c in LCOEF.items())]
check(len(sym_L) == 24 and all(P[1] == (P[0] + 1) % NC for P in sym_L),
      "exactly the 24 translations commute with L; the 24 reflections send lam to conj(lam) (antiunitary only)")
img6 = {tuple((j + P[0]) % 6 for j in range(6)) for P in sym_L}
check(img6 == {tuple((j + k) % 6 for j in range(6)) for k in range(6)},
      "on the six digit positions (tick mod 6) the clock translations act as <rho>, cyclic of order 6")
ftz = {p for p in S6 if pcomp(pcomp(p, RHO), pinv(p)) in N}
ft0 = {p for p in S6 if act_total(pinv(p), T) == T0}
check(len(ftz) == 120 and ftz == ft0,
      "through an order pi, rho becomes pi rho pi^-1; it lies in N exactly when pi^-1 T = T0 (120 of 720 orders): "
      "the clock reaches the axes only through D, so it re-states FT and does not supply it")
check(all(ctype(pcomp(pcomp(p, RHO), pinv(p))) == (6,) for p in ftz) and
      Counter(pcomp(pcomp(p, RHO), pinv(p)) for p in ftz) == Counter({c: 6 for c in SIX_N}),
      "each of the 20 six-cycles of N arises from exactly 6 orders (its 6 starting axes)")

# ================================================================ Part 5
print("Part 5: T0's two order classes and the one-digit shift")
orbits = []
left = set(ft0)
while left:
    p = left.pop()
    orb = {pcomp(a, p) for a in A}
    left -= orb
    orbits.append(orb)
check(len(orbits) == 2 and all(len(o) == 60 for o in orbits), "the 120 T0 orders form 2 A-orbits of 60 (two order classes)")
O1, O2 = orbits
shift = lambda p, k: pcomp(p, tuple((j + k) % 6 for j in range(6)))
check(all(shift(p, 1) in O2 for p in O1) and all(shift(p, 2) in O1 for p in O1),
      "the one-digit shift pi -> pi o rho exchanges the two classes; pi o rho^2 preserves each")
REV = (5, 4, 3, 2, 1, 0)                                  # time reversal j -> 5 - j
rev_same = all(pcomp(p, REV) in O1 for p in O1)
rev_swap = all(pcomp(p, REV) in O2 for p in O1)
check(rev_same or rev_swap, f"time reversal j -> 5 - j {'preserves' if rev_same else 'exchanges'} the two classes")
print(f"     time reversal j -> 5-j {'preserves each class' if rev_same else 'exchanges the classes'}")
if BETA is not None:
    D0 = (0, 2, 4, 6, 10, 9)                              # Q65 orbit 1 representative (engine axis labels)
    pi_eng = tuple(x // 2 for x in D0)
    pi_2i = tuple(pinv(BETA)[a] for a in pi_eng)          # in 2I axis labels
    check(pi_2i in ft0, "Q65's orbit-1 dictionary D0 = (0,2,4,6,10,9) has a T0 order (agrees with frame_rule)")
    from cathedral_engine.histories import q24_orbit_classes
    orb1 = sorted(q24_orbit_classes(D0))
    split = Counter(0 if tuple(pinv(BETA)[x // 2] for x in Dc) in O1 else
                    (1 if tuple(pinv(BETA)[x // 2] for x in Dc) in O2 else 2) for Dc in orb1)
    check(len(orb1) == 8 and split[2] == 0 and split[0] == 4 and split[1] == 4,
          f"orbit 1 (the 8 classes of D0's Q24 orbit, engine q24_orbit_classes) meets both T0 order classes, "
          f"4 + 4 (found {dict(split)}): R (reversal) moves it across")

print(f"certificate: {NOK[0]} checks passed, {len(FAILS)} failed, {time.time() - T_START:.1f} s")
if FAILS:
    for f in FAILS:
        print("FAILED:", f)
    sys.exit(1)
