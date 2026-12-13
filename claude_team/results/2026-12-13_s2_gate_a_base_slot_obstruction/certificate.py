#!/usr/bin/env python3
"""s2.gate_a_base_slot_obstruction: the Q55 Hopf Wilson kinetic confines every axis action to A; FT needs the odd coset.

Q55's charged Hopf Wilson kinetic is W = L_2 + L_-2 + L_4 + L_-4 on C^48 (L_n = B_n^dag L_600 B_n, L_600 = 12 - A_600,
A_600 = sum of right translations by the 12-class C_phi = {Re g = phi/2} of 2I). The six axes are the six C10
subgroups of 2I; base vertex (coset q<z>) lies on axis <q z q^-1>; E_a = projector onto the sites of axis a (two
antipodal base vertices, all four sheets). "X acts on the axes by pi" means X E_a X^-1 = E_pi(a) for all a.

Everything is exact: Z[phi]/2 integer quaternions, integer path counts, Q(zeta_5) as integer vectors, Fractions.
Traces are computed in the regular picture: B_n E_a B_n^dag = E~_a Pi_n with Pi_n = (1/10) sum_k w^{nk} R(z^k),
so t_n(a,b,c) := Tr(E_a L_n E_b L_n E_c L_n) = -Tr(Pi_n E~_a A E~_b A E~_c A) for distinct a, b, c, an integer count
of closed paths x -> x g1 -> x g1 g2 -> x g1 g2 g3 = x z^-k weighted by w^{nk} (w = e^{2 pi i/10}, w^{nk} = zeta_5^{nk/2}).

  Part 1  2I, the six axes, A = Inn(2I) on them (60), N = N_S6(A) (120), odd coset N - A.
  Part 2  Q55's carrier: C_phi, z, the 12 base cosets, axis pairing, base graph = icosahedron, 20 triangles over
          10 axis triples (the hemi-icosahedron F3), A's two orbits on the 20 triples (F3 and its complement).
  Part 3  Theorem A: second-order traces Tr(E_a W E_b W) are S6-blind; third-order t_n and t_W are non-zero exactly
          on F3 (t_W = -14, t_{+-2} = -phi^4, t_{+-4} = -phi^-4); Stab_S6(F3) = A; left translations realise all of A.
  Part 4  Theorem B: no invertible (anti)linear X commuting with W twists the 2I action by an outer automorphism:
          W = 12 - 4 phi on the 3-isotypic part (sectors +-2 only), 12 + 4/phi on the 3'-isotypic part (+-4 only).
  Part 5  Theorem C: Aut(2I) (120); the 60 outer automorphisms realise N - A on the axes as permutation operators of
          C[2I] that preserve the base fibration (those with alpha(<z>) = <z>), but carry C_phi to the conjugate
          class C' = {Re g = -1/(2 phi)}: they conjugate W to its Galois twin W', whose triangle support is the
          complement of F3.
          The Galois-symmetric W_sym (class sum over C_phi + C'): lambda(h) U_alpha realise all of N on the axes;
          its triangle trace is constant (S6-blind), so only 'contains N' is certified.
  Part 5b The URT map read in F_5 (archived observation): x -> 2x + 4 is odd of type 4.1^2.
  Part 6  Consolidation: re-execute s2.gate_a_frame_rule and s2.gate_a_ft_native_six_cycle unmodified (exit 0).
--negative-control: smuggle one fibration-preserving outer permutation operator into the commutant (skip its
commutation test); Part 3's "every realised axis permutation lies in Stab(F3)" must then fail.
"""
import subprocess
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from pathlib import Path

T_START = time.time()
NEG = "--negative-control" in sys.argv
NOK = [0]
FAILS = []
HERE = Path(__file__).resolve().parent


def check(cond, msg):
    if cond:
        NOK[0] += 1
        print("  ok   " + msg)
    else:
        FAILS.append(msg)
        print("  FAIL " + msg)


# ---------------------------------------------------------------- exact Z[phi]/2 arithmetic (as in s2.gate_a_ft_native_six_cycle)
ZERO, ONE = (0, 0), (2, 0)


def _m4(x, y):
    p, q = x
    r, s = y
    return p * r + q * s, p * s + q * r + q * s


def _comb(terms):
    A_ = B_ = 0
    for sg, x, y in terms:
        u, v = _m4(x, y)
        A_ += sg * u
        B_ += sg * v
    assert A_ % 2 == 0 and B_ % 2 == 0, "left Z[phi]/2"
    return A_ // 2, B_ // 2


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


def pcomp(p, q):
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


# Q(phi) with Fraction coefficients: (a, b) = a + b phi
def fmul(x, y):
    a, b = x
    c, d = y
    return (a * c + b * d, a * d + b * c + b * d)


def from_h(x):          # Z[phi]/2 pair -> Q(phi)
    return (Fraction(x[0], 2), Fraction(x[1], 2))


PHI = (Fraction(0), Fraction(1))


# Q(zeta_5): integer/Fraction vectors of length 5 modulo (1,1,1,1,1)
def znorm(v):
    return tuple(c - v[4] for c in v)


def zeta_from_phi(x):   # phi = 1 + zeta + zeta^4
    a, b = x
    return znorm((a + b, b, Fraction(0), Fraction(0), b))


# ================================================================ Part 1
print("Part 1: 2I exactly, the six axes, A and N = N_S6(A)")
units = []
for pos in range(4):
    for sg in (1, -1):
        v = [ZERO] * 4
        v[pos] = (2 * sg, 0)
        units.append(tuple(v))
for sgn in product((1, -1), repeat=4):
    units.append(tuple((s, 0) for s in sgn))
for perm in [p for p in permutations(range(4)) if parity(p) == 0]:
    for s1, s2, s3 in product((1, -1), repeat=3):
        vals = [ZERO, (s1, 0), (-s2, s2), (0, s3)]
        v = [None] * 4
        for k in range(4):
            v[perm[k]] = vals[k]
        units.append(tuple(v))
IDX = {u: i for i, u in enumerate(units)}
n = len(units)
check(n == 120 and len(IDX) == 120, "2I: 120 distinct icosians")
MUL = [[IDX.get(qmul(x, y), -1) for y in units] for x in units]
check(all(MUL[i][j] >= 0 for i in range(n) for j in range(n)), "closed under the Hamilton product (exact)")
E = IDX[(ONE, ZERO, ZERO, ZERO)]
INV = [IDX[qconj(u)] for u in units]


def order(i):
    k, x = 1, i
    while x != E:
        x = MUL[x][i]
        k += 1
    return k


ORD = [order(i) for i in range(n)]
check(Counter(ORD) == Counter({1: 1, 2: 1, 3: 20, 4: 30, 5: 24, 6: 20, 10: 24}), "element orders of 2I")


def powers(i):
    S, x = [E], i
    while x != E:
        S.append(x)
        x = MUL[x][i]
    return frozenset(S)


SUBS = sorted({powers(i) for i in range(n) if ORD[i] == 10}, key=lambda S: sorted(S))
SUBIDX = {S: k for k, S in enumerate(SUBS)}
check(len(SUBS) == 6, "six C10 subgroups = the six five-fold axes")


def conj_axes(g):
    return tuple(SUBIDX[frozenset(MUL[MUL[g][x]][INV[g]] for x in S)] for S in SUBS)


INNER = {g: conj_axes(g) for g in range(n)}
A = set(INNER.values())
S6 = list(permutations(range(6)))
N = {p for p in S6 if {pcomp(pcomp(p, a), pinv(p)) for a in A} == A}
ODD = N - A
check(len(A) == 60 and all(parity(a) == 0 for a in A) and len(N) == 120,
      "A = Inn(2I) on the axes (60, even); N = N_S6(A) (120)")
check(Counter(ctype(p) for p in ODD) == Counter({(2, 2, 2): 10, (6,): 20, (4, 1, 1): 30}),
      "odd coset N - A: 10 x 2^3, 20 six-cycles (FT's), 30 x 4.1^2")

# ================================================================ Part 2
print("Part 2: Q55's carrier: C_phi, z, base cosets, axes, the icosahedron and the hemi-icosahedron F3")
CPHI = [g for g in range(n) if units[g][0] == (0, 1)]            # Re g = phi/2
CCON = [g for g in range(n) if units[g][0] == (1, -1)]           # Re g = (1 - phi)/2 = -1/(2 phi)
check(len(CPHI) == 12 and all(ORD[g] == 10 for g in CPHI), "C_phi = {Re g = phi/2}: 12 elements of order 10 (Q55's class)")
check(len(CCON) == 12 and all(ORD[g] == 10 for g in CCON), "C' = {Re g = -1/(2 phi)}: the other 12 elements of order 10")
z = CPHI[0]
ZP = [E]
for _ in range(9):
    ZP.append(MUL[ZP[-1]][z])
ZEXP = {x: k for k, x in enumerate(ZP)}
check(len(ZEXP) == 10 and MUL[ZP[-1]][z] == E, "z in C_phi, <z> of order 10")
coset_of, cosets = {}, []
for x in range(n):
    if x in coset_of:
        continue
    C = frozenset(MUL[x][zk] for zk in ZP)
    for y in C:
        coset_of[y] = len(cosets)
    cosets.append(C)
check(len(cosets) == 12 and all(len(C) == 10 for C in cosets), "12 base cosets q<z> (Q55's 12 sites)")
AX = [SUBIDX[powers(MUL[MUL[x][z]][INV[x]])] for x in range(n)]   # axis of x = <x z x^-1>
check(all(AX[MUL[x][zk]] == AX[x] for x in range(n) for zk in ZP), "the axis is constant on each coset")
COSAX = [AX[next(iter(C))] for C in cosets]
check(Counter(COSAX) == Counter({a: 2 for a in range(6)}), "each axis carries exactly two base vertices (an antipodal pair)")
check(all(AX[MUL[h][x]] == INNER[h][AX[x]] for h in range(n) for x in range(n)),
      "axis(h x) = h axis(x) h^-1 for all h, x (left translation acts on the axes by conjugation)")
adj = defaultdict(int)
for x in range(n):
    for g in CPHI:
        adj[(coset_of[x], coset_of[MUL[x][g]])] += 1
EDGES = {frozenset(k) for k in adj if k[0] != k[1]}
deg = Counter(v for e in EDGES for v in e)
check(len(EDGES) == 30 and all(deg[v] == 5 for v in range(12)), "base graph of C_phi: 12 vertices, degree 5, 30 edges (Q55's icosahedron)")
check(all(COSAX[i] != COSAX[j] for i, j in map(tuple, EDGES)), "no edge joins the two vertices of one axis")
TRI = [t for t in combinations(range(12), 3) if all(frozenset(p) in EDGES for p in combinations(t, 2))]
check(len(TRI) == 20, "exactly 20 triangles (the faces)")
F3 = Counter(frozenset(COSAX[i] for i in t) for t in TRI)
check(len(F3) == 10 and set(F3.values()) == {2} and all(len(s) == 3 for s in F3),
      "the 20 faces lie over exactly 10 axis triples, two (antipodal) faces each: the hemi-icosahedron F3")
F3 = set(F3)
TRIPLES = {frozenset(t) for t in combinations(range(6), 3)}
F3C = TRIPLES - F3


def act_set(p, S):
    return {frozenset(p[i] for i in s) for s in S}


orbitsA = {frozenset(frozenset(act_set(a, {s}).pop() for a in A)) for s in TRIPLES}
check(orbitsA == {frozenset(F3), frozenset(F3C)}, "A has exactly two orbits on the 20 axis triples: F3 and its complement")
check(all(act_set(p, F3) == F3C for p in ODD), "every element of N - A maps F3 onto its complement")
STAB = {p for p in S6 if act_set(p, F3) == F3}
check(STAB == A, "Stab_S6(F3) = A exactly (the hemi-icosahedron's automorphism group, 60)")

# ================================================================ Part 3
print("Part 3: Theorem A, the trace invariants of W and the axis action of its commutant")


def path_counts(cls):
    """N2[k][(a,b)] and N3[k][(a,b,c)]: closed paths with steps in cls, closing through z^-k."""
    N2 = defaultdict(int)
    N3 = defaultdict(int)
    for g1 in cls:
        for g2 in cls:
            w12 = MUL[g1][g2]
            k2 = ZEXP.get(INV[w12])            # g1 g2 = z^-k
            if k2 is not None:
                for x in range(n):
                    a, b = AX[x], AX[MUL[x][g1]]
                    if a != b:
                        N2[(k2, a, b)] += 1
            for g3 in cls:
                k3 = ZEXP.get(INV[MUL[w12][g3]])
                if k3 is None:
                    continue
                for x in range(n):
                    a, b, c = AX[x], AX[MUL[x][g1]], AX[MUL[x][w12]]
                    if len({a, b, c}) == 3:
                        N3[(k3, a, b, c)] += 1
    return N2, N3


SECTORS = (2, -2, 4, -4)


def sheet_value(Nk, key, nn):
    """-(1/10) sum_k w^{nn k} N_k(key) as a normalised Q(zeta_5) vector (w^{nn k} = zeta^{(nn/2) k})."""
    v = [Fraction(0)] * 5
    for k in range(10):
        c = Nk.get((k,) + key, 0)
        if c:
            v[((nn // 2) * k) % 5] -= Fraction(c, 10)
    return znorm(v)


def total_value(Nk, key):
    return sum(Fraction(Nk.get((k,) + key, 0) * (4 if k % 5 == 0 else -1), -10) for k in range(10))


N2, N3 = path_counts(CPHI)
ORDPAIRS = [(a, b) for a in range(6) for b in range(6) if a != b]
ORDTRI = [t for t in permutations(range(6), 3)]
# second order: Tr(E_a L E_b L) = +Tr(Pi E~a A E~b A) for a != b (two minus signs)
sec2 = {p: tuple(-c for c in sheet_value(N2, p, 2)) for p in ORDPAIRS}
secW2 = {p: -total_value(N2, p) for p in ORDPAIRS}
check(len(set(secW2.values())) == 1 and len(set(sec2.values())) == 1,
      f"second order is S6-blind: Tr(E_a W E_b W) = {secW2[(0, 1)]} for every a != b (each pair of axes joined by 2 edges)")
tW = {t: total_value(N3, t) for t in ORDTRI}
tn = {nn: {t: sheet_value(N3, t, nn) for t in ORDTRI} for nn in SECTORS}
ZEROV = znorm([Fraction(0)] * 5)
supW = {frozenset(t) for t in ORDTRI if tW[t] != 0}
check(supW == F3 and {tW[t] for t in ORDTRI if frozenset(t) in F3} == {Fraction(-14)},
      "t_W(a,b,c) = Tr(E_a W E_b W E_c W) = -14 on every ordering of the 10 triples of F3, 0 on the other 10")
phi4 = fmul(fmul(PHI, PHI), fmul(PHI, PHI))                       # phi^4 = 2 + 3 phi
iphi4 = (Fraction(7) - phi4[0], -phi4[1])                         # phi^-4 = 7 - phi^4 = 5 - 3 phi
want = {2: zeta_from_phi((-phi4[0], -phi4[1])), -2: zeta_from_phi((-phi4[0], -phi4[1])),
        4: zeta_from_phi((-iphi4[0], -iphi4[1])), -4: zeta_from_phi((-iphi4[0], -iphi4[1]))}
for nn in SECTORS:
    supn = {frozenset(t) for t in ORDTRI if tn[nn][t] != ZEROV}
    vals = {tn[nn][t] for t in ORDTRI if frozenset(t) in F3}
    check(supn == F3 and vals == {want[nn]},
          f"sheet n = {nn:+d}: t_n = Tr(E_a L_n E_b L_n E_c L_n) = {'-phi^4' if abs(nn) == 2 else '-phi^-4'} on F3 (real), 0 off F3")
# realisation: left translations commute with every right translation (so with A_600, R(z), Pi_n, W)
check(all(MUL[MUL[h][x]][g] == MUL[h][MUL[x][g]] for h in range(n) for x in range(n) for g in CPHI + [z]),
      "lambda(h) commutes with R(g), g in C_phi + {z}: it commutes with L_600 and every Pi_n, hence with W")
REAL = {}
for h in range(n):
    perm = [None] * 6
    ok = True
    for x in range(n):
        a, b = AX[x], AX[MUL[h][x]]
        if perm[a] is None:
            perm[a] = b
        elif perm[a] != b:
            ok = False
    REAL[h] = tuple(perm) if ok else None
check(all(REAL[h] == INNER[h] for h in range(n)),
      "lambda(h) maps the sites of axis a onto those of h.a: it permutes the E_a by the conjugation action")
REALISED = set(REAL.values())
check(REALISED == A, "the axis permutations realised by left translations are exactly A (60)")
check(all(tW[tuple(p[i] for i in t)] == tW[t] for p in REALISED for t in ORDTRI),
      "t_W is invariant under every realised permutation (as the proof requires: X^-1 W X = W)")

# ================================================================ Part 4
print("Part 4: Theorem B, characters: W separates 3 from 3' (exact, Q(zeta_5) and Q(phi))")


def chi3(g):            # spin-1 character 4 Re(g)^2 - 1, in Q(phi)
    r = from_h(units[g][0])
    s = fmul(r, r)
    return (4 * s[0] - 1, 4 * s[1])


def gal(x):             # phi -> 1 - phi
    a, b = x
    return (a + b, -b)


def chi3p(g):
    return gal(chi3(g))


def ip(f1, f2):
    s = (Fraction(0), Fraction(0))
    for g in range(n):
        p = fmul(f1(g), f2(g))
        s = (s[0] + p[0], s[1] + p[1])
    return (s[0] / 120, s[1] / 120)


check(ip(chi3, chi3) == (1, 0) and ip(chi3p, chi3p) == (1, 0) and ip(chi3, chi3p) == (0, 0),
      "chi_3 = 4 Re^2 - 1 and its Galois conjugate chi_3' are distinct irreducible characters of 2I (exact)")
c0 = CPHI[0]
check(chi3(c0) == PHI and chi3p(c0) == (Fraction(1), Fraction(-1)), "chi_3(C_phi) = phi, chi_3'(C_phi) = 1 - phi = -1/phi")
lam3 = (12 - 4 * chi3(c0)[0], -4 * chi3(c0)[1])                     # 12 - |C| chi(c)/dim
lam3p = (12 - 4 * chi3p(c0)[0], -4 * chi3p(c0)[1])
check(lam3 == (12, -4) and lam3p == (8, 4) and lam3 != lam3p,
      "L_600 = 12 - 4 phi = 10 - 2 sqrt5 on the 3-isotypic part, 8 + 4 phi = 10 + 2 sqrt5 on the 3'-isotypic part")


def mult_in_sector(chi, nn):
    v = [Fraction(0)] * 5
    for k, zk in enumerate(ZP):
        cz = zeta_from_phi(chi(zk))
        sh = ((nn // 2) * k) % 5
        for e in range(5):
            v[(e + sh) % 5] += cz[e] / 10
    v = znorm(v)
    return v[0] if all(c == 0 for c in v[1:4]) else None


m3 = {nn: mult_in_sector(chi3, nn) for nn in SECTORS}
m3p = {nn: mult_in_sector(chi3p, nn) for nn in SECTORS}
check(m3 == {2: 1, -2: 1, 4: 0, -4: 0} and m3p == {2: 0, -2: 0, 4: 1, -4: 1},
      "Frobenius: 3 occurs once in sectors +-2 and not in +-4; 3' once in +-4 and not in +-2")

# ================================================================ Part 5
print("Part 5: Theorem C, Aut(2I): the outer class is realised on C[2I] only by Galois-twisting the kinetic")
def gen_closure(gens):
    G, frontier = {E}, [E]
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                y = MUL[x][g]
                if y not in G:
                    G.add(y)
                    new.append(y)
        frontier = new
    return G


s_gen = z
t_gen = next(t for t in range(n) if ORD[t] == 4 and len(gen_closure([s_gen, t])) == 120)
check(len(gen_closure([s_gen, t_gen])) == 120, "2I = <z, t> with t of order 4")


def extend(sp, tp):
    phi_map = {E: E}
    frontier = [E]
    while frontier:
        new = []
        for x in frontier:
            for g, gp in ((s_gen, sp), (t_gen, tp)):
                y, yp = MUL[x][g], MUL[phi_map[x]][gp]
                if y in phi_map:
                    if phi_map[y] != yp:
                        return None
                else:
                    phi_map[y] = yp
                    new.append(y)
        frontier = new
    if len(phi_map) != 120 or len(set(phi_map.values())) != 120:
        return None
    if all(phi_map[MUL[x][y]] == MUL[phi_map[x]][phi_map[y]] for x in range(n) for y in (s_gen, t_gen)):
        return phi_map
    return None


AUT = []
for sp in [g for g in range(n) if ORD[g] == 10]:
    for tp in [g for g in range(n) if ORD[g] == 4]:
        m = extend(sp, tp)
        if m is not None and all(m[MUL[x][y]] == MUL[m[x]][m[y]] for x in range(n) for y in range(0, n, 11)):
            AUT.append(m)
check(len(AUT) == 120, f"|Aut(2I)| = {len(AUT)} (generators of orders 10 and 4, images enumerated, homomorphism checked)")
CPHI_S, CCON_S = set(CPHI), set(CCON)
inner_aut = [m for m in AUT if {m[g] for g in CPHI} == CPHI_S]
outer_aut = [m for m in AUT if {m[g] for g in CPHI} == CCON_S]
check(len(inner_aut) == 60 and len(outer_aut) == 60, "60 automorphisms fix the class C_phi, the other 60 map it onto C'")


def aut_axes(m):
    return tuple(SUBIDX[frozenset(m[x] for x in S)] for S in SUBS)


check({aut_axes(m) for m in inner_aut} == A and {aut_axes(m) for m in outer_aut} == ODD,
      "on the axes: the C_phi-fixing ones give exactly A, the C_phi-moving (outer) ones exactly N - A")
fib_outer = [m for m in outer_aut if {m[x] for x in ZP} == set(ZP)]
check(len(fib_outer) > 0 and all(m[z] in (ZP[3], ZP[7]) for m in fib_outer),
      f"{len(fib_outer)} outer automorphisms preserve <z> (z -> z^3 or z^7): their permutation operators U_alpha preserve the base fibration")
zax = AX[E]                                   # the axis <z> of the fibre through 1
FIBT = Counter(ctype(aut_axes(m)) for m in fib_outer)
check(FIBT == Counter({(4, 1, 1): 10}) and all(aut_axes(m)[zax] == zax for m in fib_outer),
      "the 10 fibration-preserving outer automorphisms act on the axes by the 10 odd elements of type 4.1^2 fixing <z>'s axis")
ok_axes = all(AX[m[x]] == aut_axes(m)[AX[x]] for m in fib_outer for x in range(n))
check(ok_axes and {aut_axes(m) for m in fib_outer} <= ODD,
      "U_alpha maps the sites of axis a onto those of alpha(a): it permutes the E_a by an element of N - A")
check(all({m[g] for g in CPHI} == CCON_S for m in fib_outer),
      "U_alpha A_600 U_alpha^-1 = sum over C' of R(g) =: A'_600 != A_600: U_alpha intertwines W with its Galois twin W'")
sec_img = {3: {(7 * s) % 10 for s in SECTORS}, 7: {(3 * s) % 10 for s in SECTORS}}
check(all(sec_img[k] == {s % 10 for s in SECTORS} for k in (3, 7)),
      "z -> z^3 or z^7 permutes the charge sectors {+-2, +-4} among themselves (n -> 7n or 3n mod 10)")
N2c, N3c = path_counts(CCON)
supWc = {frozenset(t) for t in ORDTRI if total_value(N3c, t) != 0}
check(supWc == F3C and {total_value(N3c, t) for t in ORDTRI if frozenset(t) in F3C} == {Fraction(-14)},
      "the twin W' (class C', same sectors) has t_W' = -14 exactly on the complement of F3, 0 on F3")
# Galois-symmetric kinetic W_sym: the class sum over C_phi + C' (all 24 elements of order 10), same four sectors
CSYM = CPHI + CCON
check(all({m[g] for g in CSYM} == set(CSYM) for m in fib_outer),
      "every fibration-preserving U_alpha maps the class sum over C_phi + C' to itself (the two classes swap)")
REAL_S = A | {pcomp(INNER[h], aut_axes(m)) for h in range(n) for m in fib_outer}
check(REAL_S == N, "W_sym: lambda(h) and lambda(h) U_alpha commute with it, permute the E_a, and realise exactly N on the axes "
      "(all 20 six-cycles and all 10 odd involutions included)")
N2s, N3s = path_counts(CSYM)
tS = {t: total_value(N3s, t) for t in ORDTRI}
check(set(tS.values()) == {Fraction(4)},
      "W_sym's triangle trace is 4 on every ordered triple: S6-blind, so it gives no upper bound; only 'contains N' is "
      "certified for W_sym (whether more of S6 occurs is open)")
if NEG:
    m = fib_outer[0]
    REALISED = REALISED | {aut_axes(m)}       # outer permutation operator smuggled in, commutation test skipped
check(REALISED <= STAB, "Theorem A on the realised operators: their axis permutations lie in Stab(F3) = A (the general "
      "case is the trace-invariance proof; its inputs supp t_W = F3 and Stab(F3) = A are executed above)")

# ---------------------------------------------------------------- Part 5b: the URT map read mod sqrt5 (archive observation)
print("Part 5b: the URT map x -> 2x + phi^-2 read in Z[phi]/(sqrt5) = F_5 (archived 2026-11-12 observation, now executed)")
P1F5 = [0, 1, 2, 3, 4, "inf"]


def mob(a, b, c, d):    # x -> (a x + b)/(c x + d) on P^1(F_5)
    def f(x):
        if x == "inf":
            return "inf" if c % 5 == 0 else (a * pow(c, -1, 5)) % 5
        den = (c * x + d) % 5
        return "inf" if den == 0 else ((a * x + b) * pow(den, -1, 5)) % 5
    return tuple(P1F5.index(f(x)) for x in P1F5)


PGL = {mob(a, b, c, d) for a, b, c, d in product(range(5), repeat=4) if (a * d - b * c) % 5}
PSL = {mob(a, b, c, d) for a, b, c, d in product(range(5), repeat=4) if (a * d - b * c) % 5 in (1, 4)}
half5 = pow(2, -1, 5)
phi5 = (1 * half5) % 5                    # phi = (1 + sqrt5)/2 -> 1/2 in F_5
iphi2 = pow(phi5 * phi5, -1, 5)           # phi^-2
urt5 = mob(2, iphi2, 0, 1)
check(len(PGL) == 120 and len(PSL) == 60 and phi5 == 3 and iphi2 == 4,
      "F_5: phi = 3, phi^-2 = 4; PGL(2,5) (120) > PSL(2,5) (60) on the six points of P^1(F_5)")
check(urt5 in PGL - PSL and ctype(urt5) == (4, 1, 1) and ctype(pcomp(urt5, urt5)) == (2, 2, 1, 1),
      "x -> 2x + 4 lies in PGL(2,5) - PSL(2,5) (det 2, a non-square) with cycle type 4.1^2: odd, but neither a "
      "six-cycle nor an involution; its square is in PSL")

# ================================================================ Part 6
print("Part 6: consolidation, the constituent certificates re-executed unmodified")
for name in ("2026-12-07_s2_gate_a_frame_rule", "2026-12-13_s2_gate_a_ft_native_six_cycle"):
    d = HERE.parent / name
    t0 = time.time()
    try:
        r = subprocess.run([sys.executable, "certificate.py"], cwd=d, capture_output=True, text=True, timeout=200)
        last = (r.stdout.strip().splitlines() or ["(no output)"])[-1]
        check(r.returncode == 0, f"{name}/certificate.py exit {r.returncode} in {time.time() - t0:.1f} s: {last[:110]}")
    except Exception as exc:                                       # pragma: no cover
        check(False, f"{name}/certificate.py did not run: {exc!r}")

dt = time.time() - T_START
if FAILS:
    print(f"certificate: {NOK[0]} checks passed, {len(FAILS)} FAILED, {dt:.1f} s")
    for f in FAILS:
        print("  failed: " + f)
    sys.exit(1)
print(f"certificate: {NOK[0]} checks passed, 0 failed, {dt:.1f} s (sandbox or CI, wherever this ran). "
      "Q55's kinetic W confines every axis action to A; FT's six-cycle (N - A) moves W to its Galois twin.")
