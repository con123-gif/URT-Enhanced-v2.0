#!/usr/bin/env python3
"""s1 · P1.4i · OBSTRUCTION + CLASSIFICATION certificate: C10 on the Hopf route, degree-free, by one central element.

Setting (P1.4h): matter = the charge sheets n = +-2, +-4 of C(2I) (Q55), gauge group Q55's U(1)^12 (site phase alpha_i on the
12 Hopf base points q<z>, charge n on sheet n), allowed to change by A5-covariant integral sheet-wise shifts c_n (P1.4h);
the source is global: H8 (x) C with A5-character 2 chi_4 (P1.1, established), carrying ANY A5-covariant continuous unitary
representation of the gauge torus.  The P1.4i class (y -> T2 y on +2, C4(y, y) on +4, conjugates on -2, -4) is one case.

Parts
  A  exact: the archived 2I (hopf_charged_carrier.py) is the group of 120 icosians (exact quaternion table); the Hopf fibre
     <z> has order 10; the 12 left cosets q<z> are the base points; 2I acts on them through A5 (kernel {+-1}, image of
     order 60), transitively, with point stabilisers of order 5.
  B  the source-weight lemma: the subgroup lattice of that A5 (all 59 subgroups, by iterated closure) has indices
     {1, 5, 6, 10, 12, 15, 20, 30, 60}.  A weight w in Z^12 of an A5-covariant torus representation on a module whose
     A5-invariant subspaces have dimension 0, 4 or 8 has orbit size m with m*d in {4, 8} (d = dim of the weight space):
     only m = 1 is an index, so w is A5-fixed, i.e. constant (transitivity).  Consistency scan over all 4096 weights in
     {0,1}^12: orbit sizes <= 8 are exactly {1, 6}, and 6*d is never 4 or 8.
  C  the central element eps = (2 pi/12)(1, ..., 1): trivial on links (constant), trivial on the source (B), and
     exp(2 pi i n/12) on sheet n for every integral shift c_n; these are != 1 and pairwise distinct on n = +-2, +-4.
     Hence every C10-covariant coupling vanishes between the source and the charged sheets, at every degree, and
     every matter block between two different charged sheets vanishes.  The P1.4i class is killed for all coefficients.
  D  the R^12 (Lie-algebra) reading, classified: a coupling of net source degree m_n = p - q to sheet n is covariant at the
     constant direction iff n + 12 c_n = 12 w m_n.  For conjugation-symmetric patterns (m_2, m_4) in [-12, 12]^2: integral
     matter (all c_n in Z) iff w m_2 = 1/6, w m_4 = 1/3 (mod 1) for some w, never with w in Z; integral source (w in Z)
     never gives integral matter.  With Q55's unshifted matter (c_n = 0) the solutions are exactly m_4 = 2 m_2, w = 1/(6 m_2);
     the minimal-degree pattern admitting integral matter is (m_2, m_4) = +-(1, 2): Q60's (1,1,2,2), source charge +-2.
No fitted or measured input, no random matrix.  delta* and delta_cl do not enter.  Exits non-zero on any failure.
"""
import contextlib
import io
import itertools
import runpy
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np

T0 = time.time()
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ARCH = ROOT / "research_archive/2026-11-12_hopf_charged_carrier/hopf_charged_carrier.py"
NCHK = 0
FAILS = []


def check(cond, msg):
    global NCHK
    NCHK += 1
    print(("  ok    " if cond else "  FAIL  ") + msg, flush=True)
    if not cond:
        FAILS.append(msg)


# ---------------------------------------------------------------------------------------------- A. native 2I, Hopf base
print("A  exact: the archived 2I, its Hopf fibre <z> and the 12 base points q<z>; 2I acts on them through A5")
with contextlib.redirect_stdout(io.StringIO()):
    DAT = runpy.run_path(str(ARCH))
Gf = np.asarray(DAT["G"], dtype=float)
multA = np.asarray(DAT["mult"], dtype=np.int64)
zi = [int(t) for t in DAT["zi"]]
N = 120
S5F = 5 ** 0.5
PHIF = (1 + S5F) / 2
CAND = {(0, 0): 0.0, (2, 0): 0.5, (-2, 0): -0.5, (4, 0): 1.0, (-4, 0): -1.0,
        (1, 1): PHIF / 2, (-1, -1): -PHIF / 2, (-1, 1): 1 / (2 * PHIF), (1, -1): -1 / (2 * PHIF)}


def exact_coord(x):                   # (a, b) <-> (a + b sqrt5)/4
    hits = [k for k, v in CAND.items() if abs(v - x) < 1e-9]
    assert len(hits) == 1, x
    return hits[0]


EX = [tuple(exact_coord(float(c)) for c in row) for row in Gf]


def zm5(x, y):
    return (x[0] * y[0] + 5 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def qprod(a, b):
    s = lambda *t: (sum(u[0] for u in t), sum(u[1] for u in t))
    n = lambda u: (-u[0], -u[1])
    raw = (s(zm5(a[0], b[0]), n(zm5(a[1], b[1])), n(zm5(a[2], b[2])), n(zm5(a[3], b[3]))),
           s(zm5(a[0], b[1]), zm5(a[1], b[0]), zm5(a[2], b[3]), n(zm5(a[3], b[2]))),
           s(zm5(a[0], b[2]), zm5(a[2], b[0]), zm5(a[3], b[1]), n(zm5(a[1], b[3]))),
           s(zm5(a[0], b[3]), zm5(a[3], b[0]), zm5(a[1], b[2]), n(zm5(a[2], b[1]))))
    assert all(c[0] % 4 == 0 and c[1] % 4 == 0 for c in raw)
    return tuple((c[0] // 4, c[1] // 4) for c in raw)


IDX = {e: i for i, e in enumerate(EX)}
check(len(IDX) == N and all(IDX.get(qprod(EX[i], EX[j]), -1) == multA[i, j] for i in range(N) for j in range(N)),
      "the 120 archived icosians are distinct exact points of Z[sqrt5]/4 and the archived table is their quaternion "
      "product (14400 entries): G = 2I, exactly")
ONE = IDX[((4, 0), (0, 0), (0, 0), (0, 0))]
MONE = IDX[((-4, 0), (0, 0), (0, 0), (0, 0))]
z1 = zi[1]
check(EX[z1][0] == (1, 1) and zi[0] == ONE and len(set(zi)) == 10 and zi[5] == MONE
      and all(multA[zi[k], z1] == zi[(k + 1) % 10] for k in range(10)),
      "archived zi = <z>: Re z = phi/2, order 10, z^5 = -1 (the Hopf fibre of Q55; -1 lies in the fibre)")
COSET = {}
REPS = []
for q in range(N):
    key = frozenset(int(multA[q, t]) for t in zi)
    if key not in COSET:
        COSET[key] = len(REPS)
        REPS.append(q)
CID = [COSET[frozenset(int(multA[q, t]) for t in zi)] for q in range(N)]
check(len(REPS) == 12 and all(sum(1 for q in range(N) if CID[q] == i) == 10 for i in range(12)),
      "the left cosets q<z> partition 2I into exactly 12 fibres of 10: the 12 Hopf base points (sites of U(1)^12)")
PERM = [tuple(CID[int(multA[g, REPS[i]])] for i in range(12)) for g in range(N)]
check(all(tuple(CID[int(multA[g, q])] for q in range(N)) == tuple(PERM[g][CID[q]] for q in range(N)) for g in range(N)),
      "left multiplication g: q<z> -> gq<z> is well defined on the 12 base points (independent of the representative)")
E12 = tuple(range(12))
KER = [g for g in range(N) if PERM[g] == E12]
A5 = sorted(set(PERM))


def comp(p, r):                       # (p o r)(i) = p(r(i))
    return tuple(p[r[i]] for i in range(12))


check(sorted(KER) == sorted([ONE, MONE]) and len(A5) == 60
      and all(comp(p, r) in set(A5) for p in A5 for r in A5),
      "the action has kernel exactly {+1, -1} and image a group of 60 permutations of the 12 base points (A5 = 2I/{+-1})")
ORB0 = {p[0] for p in A5}
STAB0 = [p for p in A5 if p[0] == 0]
check(ORB0 == set(range(12)) and len(STAB0) == 5,
      "A5 is transitive on the 12 base points, with point stabilisers of order 5 (the icosahedron's vertex action)")
CHI_RE = {(4, 0): 4, (-4, 0): 4, (0, 0): 0, (2, 0): 1, (-2, 0): 1, (1, 1): -1, (-1, -1): -1, (-1, 1): -1, (1, -1): -1}
CHI4 = [CHI_RE[EX[q][0]] for q in range(N)]
check(sum(c * c for c in CHI4) == 2 * 60 and all(CHI4[g] == CHI4[multA[g, MONE]] for g in range(N)),
      "chi_4 (read off Re g) is constant on {+-g} and sum over A5 of chi_4^2 = 60: the source type chi_4 is absolutely "
      "irreducible, so the A5-invariant subspaces of H8 (x) C = 2 chi_4 (P1.1, established) have dimension 0, 4 or 8")

# ---------------------------------------------------------------------------------------------- B. source-weight lemma
print("B  the source-weight lemma: an A5-covariant torus representation on 2 chi_4 has only constant weights")


def closure(gens):
    S = {E12}
    front = [E12]
    while front:
        nxt = []
        for x in front:
            for g in gens:
                y = comp(g, x)
                if y not in S:
                    S.add(y)
                    nxt.append(y)
        front = nxt
    return frozenset(S)


SUBS = {}
for g in A5:
    H = closure([g])
    SUBS.setdefault(H, [g])
changed = True
while changed:
    changed = False
    for H, gens in list(SUBS.items()):
        for g in A5:
            if g not in H:
                K = closure(gens + [g])
                if K not in SUBS:
                    SUBS[K] = gens + [g]
                    changed = True
ORDERS = sorted(len(H) for H in SUBS)
INDICES = sorted({60 // len(H) for H in SUBS})
COUNT = {o: ORDERS.count(o) for o in sorted(set(ORDERS))}
check(len(SUBS) == 59 and COUNT == {1: 1, 2: 15, 3: 10, 4: 5, 5: 6, 6: 10, 10: 6, 12: 5, 60: 1},
      f"the subgroup lattice of this A5, by iterated closure: {len(SUBS)} subgroups, orders with multiplicity {COUNT}")
check(INDICES == [1, 5, 6, 10, 12, 15, 20, 30, 60],
      f"subgroup indices {INDICES}: no subgroup of index 2, 3, 4, 7 or 8")
ADMISSIBLE = sorted({m for m in INDICES for d in range(1, 9) if m * d in (4, 8)})
check(ADMISSIBLE == [1],
      "orbit-dimension count: a weight w in Z^12 has orbit size m = [A5 : Stab w] and the sum of its orbit's weight spaces "
      "is A5-invariant of dimension m*d (d >= 1), which must be 4 or 8; the only index with m*d in {4, 8} is m = 1")
INV_W = [w for w in itertools.product((0, 1), repeat=12) if all(w[p[i]] == w[i] for p in A5 for i in range(12))]
check(INV_W == [(0,) * 12, (1,) * 12],
      "an A5-fixed weight is constant: the A5-invariant vectors of {0,1}^12 are exactly 0 and 1 (transitivity)")
SMALL = set()
for w in itertools.product((0, 1), repeat=12):
    orb = {tuple(w[p.index(i)] for i in range(12)) for p in A5}
    if len(orb) <= 8:
        SMALL.add(len(orb))
check(SMALL == {1, 6} and all(6 * d not in (4, 8) for d in range(1, 9)),
      f"consistency scan over all 4096 weights in {{0,1}}^12: orbit sizes <= 8 are exactly {sorted(SMALL)} (6 = the antipodal "
      "pairs, stabiliser D5), and 6*d is never 4 or 8: such a weight orbit cannot sit inside 2 chi_4")
print("        Lemma: every weight of an A5-covariant continuous unitary representation of the compact torus U(1)^12 on the")
print("        source H8 (x) C is k(1, ..., 1), k in Z; its charge on the diagonal circle is 12k, a multiple of 12.")

# ---------------------------------------------------------------------------------------------- C. the central element
print("C  the central element eps = (2 pi/12)(1,...,1) of U(1)^12: trivial on links and source, exp(2 pi i n/12) on sheet n")
SHEETS = (2, -2, 4, -4)
EPS_SOURCE = [Fraction(12 * k, 12) for k in range(-6, 7)]          # eps . k(1,...,1) / 2 pi
check(all(x.denominator == 1 for x in EPS_SOURCE),
      "on the source: eps acts by exp(2 pi i * 12k/12) = 1 for every constant weight k(1,...,1) (Lemma B), so rho_s(eps) = 1")
EPS_MATTER = {n: {Fraction(n + 12 * c, 12) % 1 for c in range(-24, 25)} for n in SHEETS}
check(all(len(v) == 1 and Fraction(n, 12) % 1 in v and Fraction(n, 12) % 1 != 0 for n, v in EPS_MATTER.items()),
      "on sheet n with any integral A5-covariant shift c_n: eps acts by exp(2 pi i (n + 12 c_n)/12) = exp(2 pi i n/12), "
      "independent of c_n and != 1 for n = +-2, +-4 (phases 1/6, 5/6, 1/3, 2/3 of a turn)")
PH = {n: Fraction(n, 12) % 1 for n in SHEETS}
check(len(set(PH.values())) == 4 and all((PH[a] - PH[b]) % 1 != 0 for a, b in itertools.combinations(SHEETS, 2))
      and all(PH[n] != 0 for n in SHEETS),
      "the four eps-phases are pairwise distinct and non-trivial: eps separates the source (phase 0) and the four charged "
      "sheets from each other")
print("        Corollary (text, from the executed phases): eps is constant, so d(eps) = 0 and every link configuration a is")
print("        eps-fixed. Covariance of a coupling psi_n^dag F_n(a, y, ybar) (any function, any degree, link-dependent or not)")
print("        at g = eps reads F_n = exp(2 pi i n/12) F_n, so F_n = 0 on n = +-2, +-4; a matter block psi_m^dag M psi_n needs")
print("        exp(2 pi i (n - m)/12) = 1, so M = 0 for m != n among the charged sheets.")
P14I = {2: (1, 0), -2: (0, 1), 4: (2, 0), -4: (0, 2)}                 # (p, q): y^p ybar^q feeding sheet n
check(all(Fraction(12 * k * (p - q), 12) % 1 != Fraction(n, 12) % 1 for n, (p, q) in P14I.items() for k in range(-6, 7)),
      "P1.4i class (T2 y on +2, C4(y, y) on +4, conjugates on -2, -4): for every integral source weight k and every "
      "integral c_n the constant-direction charges never match (12k(p - q) != n mod 12): C10 kills it for all 2 + 3 "
      "complex coefficients, with no use of PC, C11 or the finite set")

# ---------------------------------------------------------------------------------------------- D. the R^12 reading
print("D  the R^12 (Lie-algebra) reading: n + 12 c_n = 12 w m_n at the constant direction, classified on [-12, 12]^2")


def w_solutions(m2, m4):
    """all w mod 1 with w*m2 = 1/6 and w*m4 = 1/3 (mod 1): integral matter shifts on all four sheets."""
    if m2 == 0 or m4 == 0:
        return set()
    out = set()
    for j in range(abs(m2)):
        w = (Fraction(1, 6) + j) / m2
        if (w * m4 - Fraction(1, 3)).denominator == 1:
            out.add(w % 1)
    return out


R = range(-12, 13)
SOL = {(a, b): w_solutions(a, b) for a in R for b in R}
OK = {k: v for k, v in SOL.items() if v}
check(all(all(w % 1 != 0 for w in v) for v in OK.values()),
      f"integral matter shifts (c_n in Z on all four sheets) occur for {len(OK)} of {len(SOL)} patterns (m_2, m_4), and "
      "for none of them with an integral source weight w: matter and source are never both integral")
check(all((Fraction(n, 12) % 1) != 0 for n in SHEETS),
      "an integral source weight w forces c_n = w m_n - n/12, never integral (n/12 not in Z): fractional matter, P1.4h's escape")
MINDEG = min(abs(a) + abs(b) for a, b in OK)
MINPAT = sorted(k for k in OK if abs(k[0]) + abs(k[1]) == MINDEG)
check(MINDEG == 3 and MINPAT == [(-1, -2), (1, 2)] and OK[(1, 2)] == {Fraction(1, 6)} and OK[(-1, -2)] == {Fraction(5, 6)},
      f"the minimal-degree patterns admitting integral matter are exactly {MINPAT} (|m_2| + |m_4| = {MINDEG}): Q60's charge-graded "
      "(1,1,2,2) class and its y <-> ybar mirror, with source weight w = 1/6 resp. -1/6 per site (diagonal charge +-2)")
check(OK.get((1, 1), set()) == set() and OK.get((-1, -1), set()) == set(),
      "the linear four-sheet pattern (1, 1) admits no integral matter shift for any w (it needs w = 1/6 and w = 1/3 mod 1): "
      "in the R^12 reading the linear lifts need fractional matter charges whatever the source charge")
UNSH = sorted(k for k in SOL if k[0] != 0 and k[1] != 0 and Fraction(2, 12) / k[0] * k[1] == Fraction(4, 12))
check(UNSH == sorted((t, 2 * t) for t in range(-6, 7) if t != 0),
      "with Q55's unshifted matter charges (c_n = 0) the constant-direction solutions in the box are exactly m_4 = 2 m_2, "
      "w = 1/(6 m_2): the charge-proportional transports m_n = t n/2, source charge 2/t")

# ---------------------------------------------------------------------------------------------- E. hypothesis (ee)
print("E  P1.4h's hypothesis (ee), executed: the only matter gauge actions compatible with Q55's L_n(a) differ from D by")
print("   sheet-wise characters; A5-covariance makes them constant, i.e. the integral shifts c_n used in C")
import flint                                                         # noqa: E402

INV = [int(np.where(multA[q] == ONE)[0][0]) for q in range(N)]
ZPOS = {zi[t]: t for t in range(10)}
CPHI = [q for q in range(N) if EX[q][0] == (1, 1)]
HOP = {}
okz = True
for i in range(12):
    for c in CPHI:
        x = int(multA[REPS[i], c])
        j = CID[x]
        u = int(multA[INV[REPS[j]], x])
        okz &= u in ZPOS
        HOP.setdefault((i, j), []).append(ZPOS.get(u))
DIAG_T = {i: sorted(HOP.get((i, i), [])) for i in range(12)}
EDGES = sorted((i, j) for (i, j) in HOP if i < j)
NB = {i: sorted(j for (a, j) in HOP if a == i and j != i) for i in range(12)}
UNITS = [(i, j) for (i, j) in HOP if i != j]
check(okz and len(CPHI) == 12 and all(DIAG_T[i] == [1, 9] for i in range(12))
      and all(len(NB[i]) == 5 and all(len(HOP[(i, j)]) == 2 for j in NB[i]) for i in range(12))
      and len(EDGES) == 30 and all((j, i) in HOP for (i, j) in EDGES),
      "Q55's coset frame: q_i c = q_j z^t for the 12 nearest neighbours c (Re c = phi/2); c in {z, z^-1} stays on the "
      "base point (t = 1, 9), the other 10 reach 5 neighbouring base points, 2 each: the base graph is 5-regular with 30 "
      "symmetric edges (the icosahedron)")
seen, front = {0}, [0]
while front:
    front = [j for i in front for j in NB[i] if j not in seen and not seen.add(j)]
check(seen == set(range(12)), "the base graph is connected")
NONZERO = all(((n * (HOP[(i, j)][0] - HOP[(i, j)][1])) % 10) != 5 for (i, j) in EDGES for n in SHEETS)
check(NONZERO,
      "every off-diagonal entry L_n(0)_ij = -(zeta^{n t1} + zeta^{n t2}) on an edge is non-zero for n = +-2, +-4 "
      "(it vanishes only if n (t1 - t2) = 5 mod 10, impossible for even n): the hopping support is the whole icosahedron")
check(len({n % 9 for n in SHEETS + (0,)}) == 5,
      "Q55's gauged entries carry exp(i n a_e) (n = 2, -2, 4, -4; diagonal and other edges frequency 0), distinct mod 9: a "
      "finite Fourier transform over a_e in (2 pi/9)Z puts in the span of {W(a)}, for each oriented edge (i, j) and each f, "
      "A_ij^(f) = L_f(0)_ij E_ij^(f) + conj(L_-f(0)_ij) E_ji^(-f) (sheet f's (i,j) entry and sheet -f's (j,i) entry share "
      "frequency f, so the span alone does not separate f from -f)")
SIDX = {n: k for k, n in enumerate(SHEETS)}


def unit(n, i, j):
    M = np.zeros((48, 48), dtype=np.int64)
    M[12 * SIDX[n] + i, 12 * SIDX[n] + j] = 1
    return M


def a_op(f, i, j):                    # support pattern of A_ij^(f), coefficients set to 1 (their non-vanishing is checked above)
    return unit(f, i, j) + unit(-f, j, i)


PURE = all((a_op(f, i, j).dot(a_op(f, j, k)) == unit(f, i, k)).all()
           for f in SHEETS for (i, j) in UNITS for k in NB[j] if k != i)
HAS2 = all(any(k != i for j in NB[i] for k in NB[j]) for i in range(12))
check(PURE and HAS2,
      "products along 2-paths separate the sheets: A_ij^(f) A_jk^(f) = L_f(0)_ij L_f(0)_jk E_ik^(f) for every 2-path "
      "i -> j -> k with k != i (the sheet -f parts multiply to E_ji E_kj = 0), every base point starts such a path; so the "
      "algebra generated by {W(a)} contains E_ik^(f), hence E_ii^(f) = E_ik E_ki (up to non-zero scalars) and "
      "E_ii^(f) A_ij^(f) = L_f(0)_ij E_ij^(f): every edge unit on each sheet separately")


def comm_rank(pairs_left, pairs_right):
    """rank of X -> (E_L X - X E_R) over all edge units; X is 12 x 12 (144 unknowns), exact over Z."""
    rows = []
    for (i, j) in pairs_left:
        for r in range(12):
            for s in range(12):
                row = [0] * 144
                if r == i:
                    row[j * 12 + s] += 1            # (E_ij X)_{rs} = delta_{ri} X_{js}
                if s == j and (pairs_right is not None):
                    row[r * 12 + i] -= 1            # (X E_ij)_{rs} = X_{ri} delta_{js}
                if any(row):
                    rows.append(row)
    return flint.fmpz_mat(rows).rank()


RK_SAME = comm_rank(UNITS, UNITS)
check(RK_SAME == 143,
      f"exact: the commutant of the 60 edge units E_ij in M_12 has dimension 144 - {RK_SAME} = 1 (scalars): on one sheet "
      "the matter gauge algebra is all of M_12(C)")
rows = []
for (i, j) in UNITS:
    for r in range(12):
        for s in range(12):
            row = [0] * 144
            if r == i:
                row[j * 12 + s] += 1                # E_ij^(n) X_nm = 0 (block (n, m), m != n)
            if any(row):
                rows.append(row)
            row2 = [0] * 144
            if s == j:
                row2[r * 12 + i] += 1               # X_mn E_ij^(n) = 0
            if any(row2):
                rows.append(row2)
RK_CROSS = flint.fmpz_mat(rows).rank()
check(RK_CROSS == 144,
      "exact: a cross-sheet block X_nm (n != m) commuting with every separated edge unit vanishes (rank 144 of 144): the "
      "commutant of {W(a)} on the four charged sheets is span{P_2, P_-2, P_4, P_-4}")
print("        Hence (text): if D' also makes W covariant, S = D^-1 D' commutes with every W(a), so S(alpha) = sum_n s_n(alpha) P_n")
print("        with s_n a character exp(i v_n . alpha), v_n in Z^12 (compact torus); A5-covariance makes v_n A5-fixed, hence")
print("        constant (A, transitivity): v_n = c_n (1, ..., 1), c_n in Z. These are exactly the shifts c_n of P1.4h and Part C.")

print("F  the escapes as a group datum: on which cover of the torus are the fractional charges characters?")
# a constant per-site charge x (source weight w, or matter shift c_n) is a character of R^12/Lambda iff x * sum(k) is an
# integer for every k in Lambda/(2 pi); on the full lattice Z^12 the admissible k are exactly those with sum(k) in den(x) Z.
ESC = {"graded (1,1,2,2), integral matter": [Fraction(1, 6)],
       "inert source, c_n = -n/12": [Fraction(-n, 12) for n in SHEETS]}
DEN = {name: max(x.denominator for x in xs) for name, xs in ESC.items()}
LCM = {name: int(np.lcm.reduce([x.denominator for x in xs])) for name, xs in ESC.items()}
check(LCM == {"graded (1,1,2,2), integral matter": 6, "inert source, c_n = -n/12": 6}
      and all(any((x * s).denominator != 1 for x in xs) for xs in ESC.values() for s in range(1, 6)),
      "both escapes are characters exactly of the 6-fold cover R^12/Lambda_6, Lambda_6 = {2 pi k : k in Z^12, sum k = 0 mod 6} "
      "(index 6 in 2 pi Z^12), and of no cover in between: a total winding sum(k) = 1..5 already breaks them")

print(f"\n{NCHK} checks, {len(FAILS)} failures, {time.time() - T0:.1f} s")
if FAILS:
    print("FAILED:")
    for f in FAILS:
        print("  " + f)
    sys.exit(1)
print("PASS (executed): under C10 with the compact torus U(1)^12, A5-covariant integral charges on matter (sheet-wise "
      "shifts) and source (any representation), the central element eps forbids every coupling of the global H8 source "
      "into the charged sheets +-2, +-4, at every degree: the P1.4i class is empty, independently of PC, C11 and the "
      "finite set.  In the R^12 reading the escapes are classified: integral matter needs fractional source weight; the "
      "minimal such pattern is Q60's (1,1,2,2) with source charge +-2.")
