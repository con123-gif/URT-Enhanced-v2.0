"""Lead review certificate for s4.a5_brackets_jacobi (P4.2).

Independent of the s4 certificate: no sympy AlgebraicField, no irreducible model, no Groebner bases.
  R1  A5 built exactly over Q(sqrt5) (own pair arithmetic) as rotations; its exact action on the
      12 icosahedron vertices (0, ±φ, ±1) and cyclic shifts gives the RATIONAL model V = Q^12 = 1+3+3'+5 (permutation module).
  R2  dim Hom_A5(Lambda^2 V, V) = 14 two ways: character formula and orbit count on vertex triples.
  R3  Hom_A5(Lambda^2 V, 1) = 0, so [V,V] lies in W = 3+3'+5 for every equivariant bracket.
  R4  The Jacobi quadrics in the 14 coordinates of the rational orbit basis span exactly 38
      (rank over Q, python-flint if present, else Fractions). The span dimension is basis-free.
  R5  Character inputs of the structural proof of the Corollary (exactly two T-orbits with
      V = u(1)+su(2)+su(3)): Lambda^2 r = r, Sym^2_0 r = 5 for r in {3,3'}; 3 != 3'; W^A5 = 0;
      r (x) r - 1 = r + 5 has no trivial part; V multiplicity-free with 4 absolutely irreducible summands.
Exits 1 on any failure.
"""
import sys
from fractions import Fraction as F
from itertools import combinations

FAILS = []
NCHK = 0
def check(name, cond):
    global NCHK
    NCHK += 1
    print(("ok   " if cond else "FAIL ") + name)
    if not cond:
        FAILS.append(name)

class Q5:
    __slots__ = ("a", "b")
    def __init__(s, a, b=0): s.a, s.b = F(a), F(b)
    def __add__(s, o): o = o if isinstance(o, Q5) else Q5(o); return Q5(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __neg__(s): return Q5(-s.a, -s.b)
    def __sub__(s, o): return s + (-(o if isinstance(o, Q5) else Q5(o)))
    def __mul__(s, o):
        o = o if isinstance(o, Q5) else Q5(o)
        return Q5(s.a * o.a + 5 * s.b * o.b, s.a * o.b + s.b * o.a)
    __rmul__ = __mul__
    def __eq__(s, o): o = o if isinstance(o, Q5) else Q5(o); return s.a == o.a and s.b == o.b
    def __hash__(s): return hash((s.a, s.b))
    def conj(s): return Q5(s.a, -s.b)
    def __repr__(s): return f"({s.a}+{s.b}r5)"

phi = Q5(F(1, 2), F(1, 2))
iphi = phi - 1
half = F(1, 2)
def mat(rows): return tuple(tuple(x if isinstance(x, Q5) else Q5(x) for x in r) for r in rows)
def mm(A, B): return tuple(tuple(sum((A[i][k] * B[k][j] for k in range(3)), Q5(0)) for j in range(3)) for i in range(3))
def mv(A, v): return tuple(sum((A[i][k] * v[k] for k in range(3)), Q5(0)) for i in range(3))
def tr(A): return A[0][0] + A[1][1] + A[2][2]
I3 = mat([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
C = mat([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
R = mat([[Q5(half), -phi * half, iphi * half], [phi * half, iphi * half, Q5(-half)], [iphi * half, Q5(half), phi * half]])
def transpose(A): return tuple(tuple(A[j][i] for j in range(3)) for i in range(3))

# R1: exact group
check("R1 R orthogonal exactly", mm(R, transpose(R)) == I3)
group = {I3}; frontier = [I3]
while frontier:
    nxt = []
    for g in frontier:
        for s in (C, R):
            h = mm(g, s)
            if h not in group:
                group.add(h); nxt.append(h)
    frontier = nxt
G = list(group)
check("R1 |G| = 60", len(G) == 60)
def order(g):
    k, h = 1, g
    while h != I3: h = mm(h, g); k += 1
    return k
ords = sorted(order(g) for g in G)
check("R1 element orders 1^1 2^15 3^20 5^24", [ords.count(k) for k in (1, 2, 3, 5)] == [1, 15, 20, 24])
verts = []
for s1 in (1, -1):
    for s2 in (1, -1):
        base = (Q5(0), phi * s1, Q5(s2))
        for k in range(3):
            verts.append(tuple(base[(i - k) % 3] for i in range(3)))
check("R1 12 distinct vertices", len(set(verts)) == 12)
vidx = {v: i for i, v in enumerate(verts)}
perms = []
ok = True
for g in G:
    p = []
    for v in verts:
        w = mv(g, v)
        if w not in vidx: ok = False; break
        p.append(vidx[w])
    perms.append(tuple(p))
check("R1 every element permutes the 12 vertices exactly", ok and len(set(perms)) == 60)
pidx = {p: i for i, p in enumerate(perms)}
sq = [pidx[tuple(p[p[i]] for i in range(12))] for p in perms]  # index of g^2

# characters (all exact)
chiV = [sum(1 for i in range(12) if p[i] == i) for p in perms]
chi3 = [tr(g) for g in G]
chi3p = [x.conj() for x in chi3]
chi5 = [(chi3[i] * chi3[i] + chi3[sq[i]]) * half - 1 for i in range(60)]
one = [Q5(1)] * 60
def ip(x, y):
    c = lambda t: t if isinstance(t, Q5) else Q5(t)
    s = sum((c(x[i]) * c(y[i]) for i in range(60)), Q5(0))  # characters are real
    return Q5(s.a / 60, s.b / 60)
for nm, ch in (("1", one), ("3", chi3), ("3'", chi3p), ("5", chi5)):
    check(f"R1 <chi_{nm}, chi_{nm}> = 1 (absolutely irreducible)", ip(ch, ch) == Q5(1))
check("R1 <chi3, chi3'> = 0 (3 and 3' inequivalent)", ip(chi3, chi3p) == Q5(0))
decomp = [ip(chiV, ch) for ch in (one, chi3, chi3p, chi5)]
check("R1 permutation module Q^12 = 1+3+3'+5", all(d == Q5(1) for d in decomp))

# R2: dim Hom(Lambda^2 V, V)
chiL2 = [F(chiV[i] ** 2 - chiV[sq[i]], 2) for i in range(60)]
dimhom = sum(chiL2[i] * chiV[i] for i in range(60)) / 60
check("R2 character formula: dim Hom_A5(L^2 V, V) = 14", dimhom == 14)
# orbit basis: orbits of G on (i,j,k), i != j; antisymmetrised orbit sum; zero if (j,i,k) in same orbit
seen = set(); basis = []
for i in range(12):
    for j in range(12):
        if i == j: continue
        for k in range(12):
            if (i, j, k) in seen: continue
            orb = {(p[i], p[j], p[k]) for p in perms}
            swp = {(b, a, c) for (a, b, c) in orb}
            seen |= orb | swp
            if orb & swp: continue  # antisymmetrisation kills it
            B = {}
            for t in orb: B[t] = B.get(t, 0) + 1
            for (a, b, c) in swp: B[(a, b, c)] = B.get((a, b, c), 0) - 1
            basis.append(B)
check("R2 orbit count: 14 antisymmetric invariant tensors", len(basis) == 14)
# equivariance + antisymmetry of each basis tensor, exactly
ok = all(B.get((a, b, c), 0) == -B.get((b, a, c), 0) for B in basis for (a, b, c) in list(B))
ok = ok and all(all(B.get((p[a], p[b], p[c]), 0) == v for (a, b, c), v in B.items()) for B in basis for p in perms)
check("R2 basis tensors antisymmetric and invariant (all 60 elements)", ok)

# R3: no component on the trivial summand
chiL2_1 = sum(chiL2) / 60
check("R3 Hom_A5(L^2 V, 1) = 0", chiL2_1 == 0)
check("R3 Hom_A5(L^2 W, 1) = 0 too (W = V - 1)", sum(F(c - 1) ** 2 - F(chiV[sq[i]] - 1) for i, c in enumerate(chiV)) / 120 == 0)

# R4: Jacobi quadric span
# bracket [e_a,e_b] = sum_c x_m B_m[a,b,c]; Jacobiator component (a<b<c, l):
#   sum_p ( [a,b]_p [p,c]_l + [b,c]_p [p,a]_l + [c,a]_p [p,b]_l )
T = [[[[0] * 12 for _ in range(12)] for _ in range(12)] for _ in range(14)]
for m, B in enumerate(basis):
    for (a, b, c), v in B.items(): T[m][a][b][c] = v
pairs = [(m, n) for m in range(14) for n in range(m, 14)]
pid = {pr: t for t, pr in enumerate(pairs)}
rows = []
for a, b, c in combinations(range(12), 3):
    for l in range(12):
        row = [0] * len(pairs)
        for m in range(14):
            Tm = T[m]
            for n in range(14):
                Tn = T[n]
                s = 0
                for p in range(12):
                    s += Tm[a][b][p] * Tn[p][c][l] + Tm[b][c][p] * Tn[p][a][l] + Tm[c][a][p] * Tn[p][b][l]
                if s:
                    row[pid[(min(m, n), max(m, n))]] += s
        if any(row): rows.append(row)
try:
    import flint
    rk = flint.fmpq_mat(len(rows), len(pairs), [x for r in rows for x in r]).rank()
    how = "python-flint fmpq_mat"
except Exception:
    M = [[F(x) for x in r] for r in rows]; rk = 0; ncol = len(pairs)
    for col in range(ncol):
        piv = next((r for r in range(rk, len(M)) if M[r][col] != 0), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for r in range(len(M)):
            if r != rk and M[r][col] != 0:
                f = M[r][col] / M[rk][col]
                M[r] = [x - f * y for x, y in zip(M[r], M[rk])]
        rk += 1
    how = "Fraction elimination"
print(f"     Jacobi rows {len(rows)}, quadratic monomials {len(pairs)}, rank {rk} ({how})")
check("R4 Jacobi quadrics span dimension 38", rk == 38)

# R5: character inputs for the structural Corollary proof
def L2(ch): return [(ch[i] * ch[i] - ch[sq[i]]) * half for i in range(60)]
def S2(ch): return [(ch[i] * ch[i] + ch[sq[i]]) * half for i in range(60)]
for nm, ch in (("3", chi3), ("3'", chi3p)):
    check(f"R5 Lambda^2 {nm} = {nm}", all(x == y for x, y in zip(L2(ch), ch)))
    check(f"R5 Sym^2 {nm} = 1 + 5", all(x == 1 + y for x, y in zip(S2(ch), chi5)))
    rr = [ch[i] * ch[i] - 1 for i in range(60)]
    check(f"R5 {nm} (x) {nm} - 1 = {nm} + 5, trivial multiplicity 0", all(x == y + z for x, y, z in zip(rr, ch, chi5)) and ip(rr, one) == Q5(0))
chiW = [Q5(c - 1) for c in chiV]
check("R5 W^A5 = 0", ip(chiW, one) == Q5(0))
check("R5 3 (x) 3' contains no 3 (= 4 + 5)", ip([chi3[i] * chi3p[i] for i in range(60)], chi3) == Q5(0))

print(f"{NCHK - len(FAILS)}/{NCHK} checks passed")
if FAILS:
    sys.exit(1)
print("LEAD REVIEW (partial scope): items 1, 2 (span 38), R3 and the Corollary's inputs re-derive; see RESULT.md")
