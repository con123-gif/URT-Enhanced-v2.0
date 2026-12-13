#!/usr/bin/env python3
"""Certificate for s1.hopf_h64_weight_classes (P1.4j, open item (ff) of P1.4i).

Question.  P1.4i's source-weight lemma says: every A5-covariant unitary representation of Q55's compact gauge torus
U(1)^12 on the hidden 8 (A5-character 2*chi4) has constant weights, so the central element eps = (2pi/12)(1,...,1)
acts trivially on the source and the charged sheets +-2, +-4 can never be fed.  Its scope left out the full native
source H64 (the 64 axis codes with the Q3 geometric A5, `histories.a5_on_codes`).  Does the lemma survive there?

Exact, executed here (integers, Fraction, the engine's exact icosahedron and exact rational P8):
  A. native carriers: the 60 rotations on the 12 vertices and on the 64 codes, the code action = the vertex action on
     the chosen 6-sets; the Q55 Hopf base points (2I / <z>, left multiplication) rebuilt by running P1.4i's certificate.
  B. the 64 codes are 4 A5-orbits, 12 + 12 + 20 + 20, stabilisers C5, C5, C3, C3; modules 1+3+3'+5 (each 12-orbit)
     and 1+3+3'+2*4+5 (each 20-orbit); faces per code 5 / 0 (the two 12-orbits), 1 / 4 (the two 20-orbits).
  C. weight stabilisers on the 12 base points: all 59 subgroups; the closed ones (full stabilisers of a weight in Z^12)
     and their charge lattices gcd(orbit sizes) Z; identical data on Q55's base points and on the vertices.
  D. code-monomial A5-covariant gradings: Z^16 = (+)_O (Z^12)^{Stab O}; charges Z on each 12-orbit, 3Z on each 20-orbit.
     Two explicit covariant families refute the weight lemma on H64: w = n e_{c(x)} (cap centre, charge n, any n)
     and w = 1_{chosen(x)} (charge 6, every code).
  E. the hidden 8 (im P8 = im U_h) lies exactly on the 40 C3-codes; it is A5-invariant under the code action.
  F. eps: C3-code monomials of every degree have charge in 3Z, phase in {0, 1/4, 1/2, 3/4}, disjoint from the sheet
     phases {1/6, 5/6, 1/3, 2/3}; so under code-monomial gradings the hidden 8 still feeds nothing, at any degree.
     Only monomials containing a cap code (12-orbit, no chi4) can pass eps.  Degree 1: a complex-linear map cannot
     feed all four sheets (two cap orbits, four charges); the real-linear (y and ybar) ones that can are exactly the
     8 charge pairs (Q_A, Q_B) in {+-2} x {+-4} and {+-4} x {+-2}.  The indicator grading (charge 6) feeds nothing.
  H. non-monomial gradings (Frobenius reciprocity, exact in Q(sqrt5, zeta)): every Ind_{C5}, Ind_{C3}, Ind_{C2} type fits
     in H64; Ind_{C5}(lambda != 1) = 3+4+5 or 3'+4+5 and Ind_{C3}(lambda != 1) contain chi4 once, so F's hidden-8
     verdict is a statement about code-monomial gradings only.
  G. link transport: Q55's base graph (icosahedron) is connected, so its edge vectors span the sum-zero lattice of Z^12:
     a source monomial of total weight W can be transported gauge-covariantly into sheet n at any base point iff
     sum(W) = n.  (The A5-covariant assembly of such a coupling is NOT built here.)
Exits non-zero on any failure.
"""
import contextlib
import io
import itertools
import math
import runpy
import sys
import time
from fractions import Fraction
from pathlib import Path

T0 = time.time()
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from cathedral_engine import geometry as G          # noqa: E402
from cathedral_engine import histories as HS        # noqa: E402

NCHK = 0
FAILS = []


def check(cond, msg):
    global NCHK
    NCHK += 1
    print(("  ok   " if cond else "  FAIL ") + msg)
    if not cond:
        FAILS.append(msg)


def comp(p, r):                                      # (p o r)(i) = p(r(i))
    return tuple(p[i] for i in r)


def closure(gens, e):
    H = {e}
    frontier = [e]
    while frontier:
        new = []
        for h in frontier:
            for g in gens:
                x = comp(g, h)
                if x not in H:
                    H.add(x)
                    new.append(x)
        frontier = new
    return frozenset(H)


def orbits_of(perms, n):
    seen, out = set(), []
    for x in range(n):
        if x not in seen:
            O = sorted({p[x] for p in perms})
            seen |= set(O)
            out.append(O)
    return out


# ------------------------------------------------------------------------------------------- A. native carriers
print("A. native carriers")
ROT = G.a5_rotations()
VPERM = [tuple(g) for g, _ in ROT]
CLS = [G.a5_class_of(R) for _, R in ROT]
CPERM = [tuple(p) for p in HS.a5_on_codes()]
CODES = [HS.chosen(c) for c in range(64)]
PAIRS = G.antipodal_pairs()
ANTI = {}
for a, b in PAIRS:
    ANTI[a], ANTI[b] = b, a
E12 = tuple(range(12))
check(len(set(VPERM)) == 60 and E12 in VPERM, "A1: the 60 proper rotations act faithfully on the 12 vertices")
check(len(set(CPERM)) == 60, "A2: they act faithfully on the 64 axis codes (Q3 geometric A5)")
check(all(len(CODES[c]) == 6 and all((ANTI[v] in CODES[c]) is False for v in CODES[c]) for c in range(64))
      and len(set(CODES)) == 64, "A3: each code is a 6-set with exactly one vertex from each antipodal pair (64 of them)")
check(all(CODES[CPERM[k][c]] == frozenset(VPERM[k][v] for v in CODES[c]) for k in range(60) for c in range(64)),
      "A4: the code action is the vertex action on the chosen 6-sets (same rotation, same index)")
check(sorted({CLS.count(c) for c in set(CLS)}) == [1, 12, 15, 20] and CLS.count("5A") == 12 and CLS.count("5B") == 12,
      "A5: class sizes 1, 15, 20, 12, 12 (labels 1, 2, 3, 5A, 5B from exact traces)")

# Q55's Hopf base points (2I acting on the 12 cosets q<z> by left multiplication), rebuilt by P1.4i's certificate
P14I = ROOT / "claude_team/results/2026-12-07_s1_hopf_central_element_c10/certificate.py"
_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    G14 = runpy.run_path(str(P14I), run_name="p14i_import")
A5Q = sorted(set(tuple(p) for p in G14["PERM"]))
check(len(A5Q) == 60 and E12 in A5Q, "A6: Q55's 2I acts on its 12 Hopf base points through A5 = 2I/{+-1} (60 perms; "
      "rebuilt by running P1.4i's certificate, which passed)")
check(not G14["FAILS"], "A7: the imported P1.4i build reports no failures")

# ------------------------------------------------------------------------------------------- B. code orbits
print("B. the 64 codes as an A5-set")
CORB = orbits_of(CPERM, 64)
SIZES = sorted(len(O) for O in CORB)
check(SIZES == [12, 12, 20, 20], f"B1: the 64 codes form 4 orbits of sizes {SIZES}")
STAB = {}
for O in CORB:
    x0 = O[0]
    STAB[x0] = [k for k in range(60) if CPERM[k][x0] == x0]
check(sorted(len(s) for s in STAB.values()) == [3, 3, 5, 5],
      "B2: stabilisers of the orbit representatives have orders 5, 5 (12-orbits) and 3, 3 (20-orbits)")
CSIZE = {"1": 1, "2": 15, "3": 20, "5A": 12, "5B": 12}


def decompose(fix):
    """multiplicities of 1, 3, 3', 4, 5 in a permutation character given as {class: value} with 5A = 5B."""
    p1, p2, p3, p5 = fix["1"], fix["2"], fix["3"], fix["5A"]
    m1 = Fraction(p1 + 15 * p2 + 20 * p3 + 24 * p5, 60)
    m3 = Fraction(3 * p1 - 15 * p2 + 12 * p5, 60)            # phi-terms cancel because chi(5A) = chi(5B) here
    m4 = Fraction(4 * p1 + 20 * p3 - 24 * p5, 60)
    m5 = Fraction(5 * p1 + 15 * p2 - 20 * p3, 60)
    return (m1, m3, m3, m4, m5)


def perm_char(perms, pts):
    vals = {}
    for k, p in enumerate(perms):
        vals.setdefault(CLS[k], set()).add(sum(1 for x in pts if p[x] == x))
    ok = all(len(v) == 1 for v in vals.values())
    fix = {c: next(iter(v)) for c, v in vals.items()}
    return ok, fix


okv, fixv = perm_char(VPERM, range(12))
check(okv and fixv["5A"] == fixv["5B"] and decompose(fixv) == (1, 1, 1, 0, 1),
      "B3: table check: vertex 12 = 1 + 3 + 3' + 5")
FACES = [tuple(f) for f in G.icosahedron()["faces"]]
FIDX = {frozenset(f): i for i, f in enumerate(FACES)}
FPERM = [tuple(FIDX[frozenset(p[v] for v in f)] for f in FACES) for p in VPERM]
okf, fixf = perm_char(FPERM, range(20))
check(okf and decompose(fixf) == (1, 1, 1, 2, 1), "B4: table check: face 20 = 1 + 3 + 3' + 2*4 + 5")
okc, fixc = perm_char(CPERM, range(64))
check(okc and decompose(fixc) == (4, 4, 4, 4, 4), "B5: codes 64 = 4*(1 + 3 + 3' + 4 + 5) (s4 census A8, re-derived)")
MODS = {}
for O in CORB:
    ok, fx = perm_char(CPERM, O)
    MODS[O[0]] = decompose(fx)
    check(ok and fx["5A"] == fx["5B"], f"B6: orbit of size {len(O)}: permutation character {fx} is a class function, 5A = 5B")
check(all(MODS[O[0]] == ((1, 1, 1, 0, 1) if len(O) == 12 else (1, 1, 1, 2, 1)) for O in CORB),
      "B7: each 12-orbit is 1 + 3 + 3' + 5 (no chi4); each 20-orbit is 1 + 3 + 3' + 2*4 + 5")
MM = HS.M_matrix()
NF = {O[0]: {sum(MM[c]) for c in O} for O in CORB}
check(sorted(tuple(sorted(v)) for v in NF.values()) == [(0,), (1,), (4,), (5,)],
      "B8: faces inside the code: 5 and 0 on the two 12-orbits (cap, anti-cap), 1 and 4 on the two 20-orbits")
CAP12 = sorted(c for O in CORB if len(O) == 12 for c in O)
C3_40 = sorted(c for O in CORB if len(O) == 20 for c in O)

# cap centre: the C5-fixed vertex contained in the code
CENTRE = {}
for O in CORB:
    if len(O) != 12:
        continue
    for x in O:
        st = [k for k in range(60) if CPERM[k][x] == x]
        fixed = [v for v in range(12) if all(VPERM[k][v] == v for k in st)]
        inside = [v for v in fixed if v in CODES[x]]
        CENTRE[x] = inside[0] if len(fixed) == 2 and len(inside) == 1 else None
check(all(v is not None for v in CENTRE.values()) and len(CENTRE) == 24,
      "B9: every 12-orbit code x has a C5 stabiliser fixing exactly {v, -v}, and contains exactly one of them: c(x)")
check(all(CENTRE[CPERM[k][x]] == VPERM[k][CENTRE[x]] for k in range(60) for x in CAP12),
      "B10: x -> c(x) is A5-equivariant on the 24 cap codes")

# ------------------------------------------------------------------------------------------- C. weight stabilisers
print("C. weight stabilisers on the 12 base points (geometric vertices and Q55's base points)")


def subgroup_data(perms):
    e = E12
    subs = {frozenset([e])}
    for a in perms:
        for b in perms:
            subs.add(closure([a, b], e))
    data = []
    for H in subs:
        orbs = orbits_of(list(H), 12)
        osz = tuple(sorted(len(o) for o in orbs))
        hbar = frozenset(g for g in perms if all(sorted(g[i] for i in o) == o for o in orbs))
        data.append((len(H), osz, hbar == H, math.gcd(*osz)))
    return subs, sorted(data)


SUBV, DATAV = subgroup_data(VPERM)
SUBQ, DATAQ = subgroup_data(A5Q)
check(len(SUBV) == 59 and len(SUBQ) == 59, "C1: 59 subgroups in both models")
check(DATAV == DATAQ, "C2: (order, orbit sizes on the 12 points, closed?, charge gcd) agree subgroup by subgroup "
      "(as multisets) between the vertices and Q55's Hopf base points")
CLOSED = sorted({(o, osz, g) for o, osz, c, g in DATAV if c})
NOTCLOSED = sorted({(o, osz) for o, osz, c, g in DATAV if not c})
print("     closed weight stabilisers (order, orbit sizes, charge gcd):")
for row in CLOSED:
    print("       ", row)
print("     not closed:", NOTCLOSED)
EXPECT = [(1, (1,) * 12, 1), (2, (2,) * 6, 2), (3, (3, 3, 3, 3), 3), (4, (4, 4, 4), 4), (5, (1, 1, 5, 5), 1),
          (6, (6, 6), 6), (10, (2, 10), 2), (60, (12,), 12)]
check(CLOSED == EXPECT, "C3: closed stabilisers C1, C2, C3, V4, C5, D3, D5, A5 with charge lattices "
      "Z, 2Z, 3Z, 4Z, Z, 6Z, 2Z, 12Z")
check(NOTCLOSED == [(12, (12,))], "C4: A4 is the only non-closed subgroup (it acts freely and transitively: closure A5)")
check(all(osz == (1, 1, 5, 5) for o, osz, c, g in DATAV + DATAQ if o == 5)
      and all(osz == (3, 3, 3, 3) for o, osz, c, g in DATAV + DATAQ if o == 3),
      "C5: in both models every C5 has orbits 1,1,5,5 and every C3 has 3,3,3,3 (so the code-orbit data transfer "
      "to Q55's base points under any isomorphism of the two A5's)")

# ------------------------------------------------------------------------------------------- D. code-monomial gradings
print("D. code-monomial A5-covariant gradings of H64")
RANK, GCD = {}, {}
for O in CORB:
    x0 = O[0]
    H0 = [VPERM[k] for k in STAB[x0]]
    orbs = orbits_of(H0, 12)
    RANK[x0] = len(orbs)
    GCD[x0] = math.gcd(*(len(o) for o in orbs))
check(sorted(RANK.values()) == [4, 4, 4, 4], "D1: (Z^12)^{Stab x0} has rank 4 on each orbit: code-monomial gradings = Z^16")
check(sorted((len(O), GCD[O[0]]) for O in CORB) == [(12, 1), (12, 1), (20, 3), (20, 3)],
      "D2: attainable code charges: all of Z on each 12-orbit, exactly 3Z on each 20-orbit")


def weight_vec(vs, mult=1):
    w = [0] * 12
    for v in vs:
        w[v] += mult
    return tuple(w)


def gact(k, w):                                      # (g.w)_i = w_{g^{-1} i}
    out = [0] * 12
    for i in range(12):
        out[VPERM[k][i]] = w[i]
    return tuple(out)


ok_ind = all(weight_vec(CODES[CPERM[k][x]]) == gact(k, weight_vec(CODES[x])) for k in range(60) for x in range(64))
check(ok_ind, "D3: the indicator grading w(x) = 1_{chosen(x)} is A5-covariant on all 64 codes")
check(len({weight_vec(CODES[x]) for x in range(64)}) == 64 and all(sum(weight_vec(CODES[x])) == 6 for x in range(64)),
      "D4: its weights are non-constant (64 distinct) with charge 6 on every code: the weight lemma FAILS on H64")
ok_cap = all(weight_vec([CENTRE[CPERM[k][x]]], n) == gact(k, weight_vec([CENTRE[x]], n))
             for n in (2, -2, 4, -4) for k in range(60) for x in CAP12)
check(ok_cap, "D5: the cap-centre gradings w(x) = n e_{c(x)} are A5-covariant on the 24 cap codes for n = +-2, +-4 "
      "(charge n)")
# completeness on a C3-orbit: every Stab-fixed weight has charge in 3Z, and 3 itself occurs
for O in CORB:
    if len(O) == 20:
        x0 = O[0]
        H0 = [VPERM[k] for k in STAB[x0]]
        orbs = orbits_of(H0, 12)
        charges = {sum(len(o) * a for o, a in zip(orbs, vals)) for vals in itertools.product(range(-2, 3), repeat=4)}
        check(all(q % 3 == 0 for q in charges) and 3 in charges and -3 in charges,
              f"D6: C3-orbit rep {x0}: Stab-fixed weights (box [-2,2]^4) have charges exactly in 3Z, +-3 attained")

# ------------------------------------------------------------------------------------------- E. hidden 8
print("E. where the hidden 8 sits")
P8 = HS.carrier_projectors()["P8"]
SUPP = sorted({a for a in range(64) for b in range(64) if P8[a][b] != 0})
check(SUPP == C3_40, "E1: im P8 (= im U_h) is supported exactly on the 40 C3-codes (the two 20-orbits)")
check(set(HS.uh_support()) == set(C3_40), "E2: = histories.uh_support() (words with 1 or 4 faces)")
check(all(P8[CPERM[k][a]][CPERM[k][b]] == P8[a][b] for k in range(60) for a in C3_40 for b in C3_40),
      "E3: P8 commutes with the code action (im P8 is an A5-submodule of H64)")
check(sum(P8[a][a] for a in range(64)) == 8, "E4: tr P8 = 8")
check(all(MODS[O[0]][3] == 0 for O in CORB if len(O) == 12),
      "E5: the cap-code span 2*(1+3+3'+5) has no chi4 component, so H64's whole chi4-isotypic part (4*chi4) "
      "lies on the C3-codes")

# ------------------------------------------------------------------------------------------- F. eps
print("F. the central element eps = (2pi/12)(1,...,1)")
SHEET_PH = {n: Fraction(n, 12) % 1 for n in (2, -2, 4, -4)}
C3_PH = {Fraction(3 * k, 12) % 1 for k in range(-12, 13)}
check(C3_PH == {Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)},
      "F1: C3-code charges 3Z give eps-phases {0, 1/4, 1/2, 3/4}, a subgroup of Q/Z (closed under sums and negation)")
check(not (C3_PH & set(SHEET_PH.values())),
      "F2: disjoint from the sheet phases {1/6, 5/6, 1/3, 2/3}: under every code-monomial grading no monomial of any "
      "degree in C3-code variables (so none in the hidden 8) passes eps into +-2, +-4")
check(all(Fraction(q, 12) % 1 == SHEET_PH[n] for n in SHEET_PH for q in [n]),
      "F3: a cap code of charge n passes eps into sheet n (charge n is attainable by D5)")
# degree-1 classification over the two cap orbits A, B (charges QA, QB in Z) and C3 charges 3Z
BOX = range(-12, 13)
CL = [(qa, qb) for qa in BOX for qb in BOX
      if all(((n % 12) in {qa % 12, qb % 12}) or (n % 3 == 0) for n in (2, -2, 4, -4))]
check(CL == [], "F4: complex-linear (y only): no charge pair (QA, QB) in [-12,12]^2 lets eps admit all four sheets "
      "(two cap orbits, four sheet charges, C3 codes give only 3Z)")
RL = [(qa, qb) for qa in BOX for qb in BOX
      if {2, -2, 4, -4} <= {qa, -qa, qb, -qb}]
check(sorted(RL) == sorted([(a, b) for a in (2, -2) for b in (4, -4)] + [(b, a) for a in (2, -2) for b in (4, -4)]),
      f"F5: real-linear (y and ybar), exact charge matching: exactly 8 pairs (QA, QB) = {sorted(RL)}")

IND_PH = {Fraction(6 * k, 12) % 1 for k in range(-12, 13)}
check(IND_PH == {Fraction(0), Fraction(1, 2)} and not (IND_PH & set(SHEET_PH.values())),
      "F6: under the indicator grading (every code charge 6) every monomial has eps-phase 0 or 1/2: it feeds none of "
      "+-2, +-4 at any degree; feeding needs a grading that singles out the cap centre (a declared choice)")

# ------------------------------------------------------------------------------------------- G. link transport
print("G. link transport on Q55's base graph")
EDGES = sorted({tuple(sorted(e)) for f in FACES for e in itertools.combinations(f, 2)})
ADJ = {i: set() for i in range(12)}
for i, j in EDGES:
    ADJ[i].add(j)
    ADJ[j].add(i)
seen, stack, tree = {0}, [0], []
while stack:
    u = stack.pop()
    for v in sorted(ADJ[u]):
        if v not in seen:
            seen.add(v)
            stack.append(v)
            tree.append((u, v))
check(len(EDGES) == 30 and all(len(ADJ[i]) == 5 for i in range(12)) and len(seen) == 12 and len(tree) == 11,
      "G1: vertex graph = icosahedron (30 edges, 5-regular, connected; spanning tree of 11 edges)")
# the 11 tree edge vectors e_u - e_v form a Z-basis of the sum-zero lattice: solve n e_i - W = sum k_e (e_u - e_v)
def transport_coeffs(target):                     # target in Z^12 with sum 0 -> integer edge coefficients on the tree
    t = list(target)
    k = {}
    for (u, v) in reversed(tree):                 # leaves first: push the excess at v onto u along edge (u, v)
        k[(u, v)] = -t[v]                         # coefficient of (e_u - e_v) removes t[v]
        t[u] += t[v]
        t[v] = 0
    return k, t


okT = True
for x in CAP12[:6] + C3_40[:6]:
    for n in (2, -2, 4, -4, 6):
        for i in (0, 5, 11):
            W = weight_vec(CODES[x])
            tgt = [(n if j == i else 0) - W[j] for j in range(12)]
            if sum(tgt) != 0:
                continue
            k, rest = transport_coeffs(tgt)
            rebuilt = [0] * 12
            for (u, v), c in k.items():
                rebuilt[u] += c
                rebuilt[v] -= c
            okT &= all(r == 0 for r in rest) and rebuilt == tgt
check(okT, "G2: whenever sum(W) = n, integer link exponents along the tree carry W to n e_i exactly (sampled codes, "
      "sheets, base points); the converse holds since every link monomial has weight sum 0")

# ------------------------------------------------------------------------------------------- H. non-monomial gradings
print("H. general (non-monomial) gradings: which cyclic weight-orbit types Ind_H(lambda) fit in H64, and carry chi4")
import sympy as sp                                                   # noqa: E402

PHI_S = (1 + sp.sqrt(5)) / 2
CHI = {"1": {"1": 1, "2": 1, "3": 1, "5A": 1, "5B": 1},
       "3": {"1": 3, "2": -1, "3": 0, "5A": PHI_S, "5B": 1 - PHI_S},
       "3'": {"1": 3, "2": -1, "3": 0, "5A": 1 - PHI_S, "5B": PHI_S},
       "4": {"1": 4, "2": 0, "3": 1, "5A": -1, "5B": -1},
       "5": {"1": 5, "2": 1, "3": -1, "5A": 0, "5B": 0}}
IRR = ["1", "3", "3'", "4", "5"]
# table checks: orthonormality with the class sizes, and the code character decomposed with the phi-values
ORTH = all(sp.simplify(sum(CSIZE[c] * CHI[r][c] * CHI[s][c] for c in CSIZE) / sp.Integer(60) - (1 if r == s else 0)) == 0
           for r in IRR for s in IRR)
check(ORTH, "H0a: the A5 table (5A = class of rotation trace phi, the engine's label) is orthonormal, exactly")
MC = tuple(sp.simplify(sum(CSIZE[c] * fixc[c] * CHI[r][c] for c in CSIZE) / sp.Integer(60)) for r in IRR)
check(MC == (4, 4, 4, 4, 4), "H0b: with the phi-values, codes 64 = 4*(1+3+3'+4+5) again")
IDX = {p: k for k, p in enumerate(VPERM)}


def induced_mults(m):
    """multiplicities of 1,3,3',4,5 in Ind_{<h>}(lambda_k), k = 0..m-1, for one element h of order m."""
    h = next(p for p in VPERM if p != E12 and comp_pow(p, m) == E12 and all(comp_pow(p, j) != E12 for j in range(1, m)))
    zeta = sp.exp(2 * sp.pi * sp.I / m)
    out = []
    for k in range(m):
        row = []
        for r in IRR:
            s = sum(CHI[r][CLS[IDX[comp_pow(h, j)]]] * zeta ** (-k * j) for j in range(m))
            v = sp.nsimplify(sp.simplify(sp.expand_complex(s / m)))
            row.append(v)
        out.append(tuple(row))
    return out


def comp_pow(p, j):
    x = E12
    for _ in range(j):
        x = comp(p, x)
    return x


H64M = (4, 4, 4, 4, 4)
IND = {m: induced_mults(m) for m in (5, 3, 2)}
for m, rows in IND.items():
    for k, row in enumerate(rows):
        print(f"     Ind_C{m}(lambda_{k}) = " + " + ".join(f"{v}*{r}" for v, r in zip(row, IRR) if v != 0))
check(all(all(v.is_integer and 0 <= v <= 4 for v in row) for rows in IND.values() for row in rows),
      "H1: every Ind_{C5}(lambda), Ind_{C3}(lambda), Ind_{C2}(lambda) has integral multiplicities <= 4: each fits in H64")
check(IND[5][0] == (1, 1, 1, 0, 1) and all(row[3] == 1 for row in IND[5][1:]),
      "H2: Ind_C5(1) = 1+3+3'+5 (no chi4); every Ind_C5(lambda), lambda != 1, contains chi4 exactly once")
check(IND[3][0] == (1, 1, 1, 2, 1) and all(row[3] == 1 for row in IND[3][1:]),
      "H3: Ind_C3(1) = 1+3+3'+2*4+5; Ind_C3(lambda != 1) contains chi4 once")
check(sorted(IND[5][1:]) == sorted([(0, 1, 0, 1, 1), (0, 1, 0, 1, 1), (0, 0, 1, 1, 1), (0, 0, 1, 1, 1)]),
      "H4: Ind_C5(lambda != 1) = 3+4+5 (two lambdas) or 3'+4+5 (two lambdas)")

print()
print(f"{NCHK} checks, {len(FAILS)} failures, {time.time() - T0:.1f} s")
if FAILS:
    print("FAILED:", *FAILS, sep="\n  ")
    sys.exit(1)
print("PASS (executed): on the full native source H64 (64 axis codes, Q3 geometric A5) the P1.4i weight lemma fails: "
      "A5-covariant compact-torus gradings with non-constant integral weights exist (charge 6 indicator grading; cap "
      "centre n e_c(x) for any n).  The codes are 12+12+20+20 (C5, C5, C3, C3); code charges are Z on the 24 cap codes "
      "and 3Z on the 40 C3-codes, which carry the whole hidden 8 and chi4-part.  Under code-monomial gradings eps still "
      "forbids every C3-code (hence hidden-8) coupling into +-2, +-4 at every degree; only the cap codes (1+3+3'+5, no "
      "chi4) can pass it, and at degree 1 exactly the 8 real-linear charge pairs (+-2,+-4), (+-4,+-2) feed all four.")
