#!/usr/bin/env python3
"""Scout sanity check for literature/a5_in_su3.md (exact arithmetic in Q(sqrt5), sympy).

Not a team result and not a registered certificate: it re-derives, exactly, the standard character facts the
literature note quotes, so that the note can mark them [S] (executed in the sandbox) instead of [C] (cited).
Exits non-zero on any failure. Run from anywhere: python claude_team/literature/a5_su3_character_check.py

Checks:
  1. The A5 character table (classes e, 2A, 3A, 5A, 5B; sizes 1, 15, 20, 12, 12) is orthonormal.
  2. 3x3 = 1+3+5, 3'x3' = 1+3'+5, 3x3' = 4+5; Lambda^2 3 = 3, Sym^2 3 = 1+5 (and the same with 3').
  3. The adjoint of SU(3) restricted along sigma: A5 -> SU(3) has character |chi_sigma|^2 - 1, which is
     8*1 (sigma = 1+1+1), 3+5 (sigma = 3), 3'+5 (sigma = 3').  Every 3-dim rep of A5 is 1+1+1, 3 or 3'
     (A5 has irreps of dims 1, 3, 3, 4, 5 only), so these are all the cases.
  All arithmetic is exact: sympy Integer / sqrt(5); every value is compared with exact integers.
  4. SO(3) -> A5 branching for spin l = 0..6 via chi_l(theta) = 1 + 2 sum_{m=1}^{l} cos(m theta):
     l=1 -> 3, l=2 -> 5, l=3 -> 3'+4 (so SU(3) 8 = (l=1)+(l=2) -> 3+5 along the real SO(3), as in item 3).
  6. SU(3) irreps V(p,q), p+q <= 6 (selected), restricted to SO(3) and then to A5 along sigma = 3: exact Schur
     polynomials; gives the A5 content b_R^sigma independently of any Cathedral construction.
  5. Orders: among the exceptional (type E) finite subgroups of SU(3), only Sigma(60), Sigma(60)xZ3 and
     Sigma(360x3) have order divisible by 60 (naming convention: Sigma(n x 3) has order 3n).
"""
import sys
from sympy import sqrt, simplify, cos, pi, Integer

ok = True
def check(name, cond):
    global ok
    print(("ok   " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

s5 = sqrt(5)
phi = (1 + s5) / 2
sizes = [1, 15, 20, 12, 12]                      # e, 2A, 3A, 5A, 5B
angles = [0, pi, 2 * pi / 3, 2 * pi / 5, 4 * pi / 5]   # rotation angle of each class in the icosahedral A5 < SO(3)
sq = [0, 0, 2, 4, 3]                              # power map g -> g^2 (class index): 5A^2 = 5B, 5B^2 = 5A
chi = {
    "1": [1, 1, 1, 1, 1],
    "3": [3, -1, 0, phi, 1 - phi],
    "3'": [3, -1, 0, 1 - phi, phi],
    "4": [4, 0, 1, -1, -1],
    "5": [5, 1, -1, 0, 0],
}

def exact(v):
    return not v.has(__import__("sympy").Float)

def ip(a, b):
    return simplify(sum(s * x * y for s, x, y in zip(sizes, a, b)) / Integer(60))   # all A5 characters are real

def dec(c):
    out = {k: ip(c, v) for k, v in chi.items()}
    if not all(exact(v) for v in out.values()):      # refuse floating-point arithmetic anywhere
        print("FAIL non-exact value in", out)
        sys.exit(1)
    return out

def comb(**m):
    return {k: m.get(k.replace("'", "p"), 0) for k in chi}

def prod(a, b):
    return [simplify(x * y) for x, y in zip(a, b)]

# 1. orthonormality
check("A5 character table orthonormal", all(ip(chi[a], chi[b]) == (1 if a == b else 0) for a in chi for b in chi))

# 2. tensor products, Lambda^2, Sym^2
check("3x3 = 1+3+5", dec(prod(chi["3"], chi["3"])) == {"1": 1, "3": 1, "3'": 0, "4": 0, "5": 1})
check("3'x3' = 1+3'+5", dec(prod(chi["3'"], chi["3'"])) == {"1": 1, "3": 0, "3'": 1, "4": 0, "5": 1})
check("3x3' = 4+5", dec(prod(chi["3"], chi["3'"])) == {"1": 0, "3": 0, "3'": 0, "4": 1, "5": 1})
for s in ("3", "3'"):
    c = chi[s]
    lam2 = [simplify((c[i] ** 2 - c[sq[i]]) / Integer(2)) for i in range(5)]
    sym2 = [simplify((c[i] ** 2 + c[sq[i]]) / Integer(2)) for i in range(5)]
    check(f"Lambda^2 {s} = {s}", dec(lam2) == {k: (1 if k == s else 0) for k in chi})
    check(f"Sym^2 {s} = 1+5", dec(sym2) == {"1": 1, "3": 0, "3'": 0, "4": 0, "5": 1})

# 3. adjoint characters |chi_sigma|^2 - 1
triv3 = [3, 3, 3, 3, 3]
adj = lambda c: [simplify(x * x - 1) for x in c]
check("adjoint along sigma = 1+1+1 is 8*1", dec(adj(triv3)) == {"1": 8, "3": 0, "3'": 0, "4": 0, "5": 0})
check("adjoint along sigma = 3 is 3+5", dec(adj(chi["3"])) == {"1": 0, "3": 1, "3'": 0, "4": 0, "5": 1})
check("adjoint along sigma = 3' is 3'+5", dec(adj(chi["3'"])) == {"1": 0, "3": 0, "3'": 1, "4": 0, "5": 1})

# 4. SO(3) spin-l restriction to the icosahedral A5
def chil(l):
    return [simplify(1 + 2 * sum(cos(m * t) for m in range(1, l + 1))) for t in angles]
expect = {
    0: {"1": 1},
    1: {"3": 1},
    2: {"5": 1},
    3: {"3'": 1, "4": 1},
    4: {"4": 1, "5": 1},
    5: {"3": 1, "3'": 1, "5": 1},
    6: {"1": 1, "3": 1, "4": 1, "5": 1},
}
for l, e in expect.items():
    got = dec(chil(l))
    want = {k: e.get(k, 0) for k in chi}
    check(f"SO(3) spin {l} -> A5: {'+'.join(k for k in chi if want[k] for _ in range(want[k]))}", got == want)
check("SU(3) 8 along real SO(3) = (l=1)+(l=2) -> 3+5",
      dec([simplify(a + b) for a, b in zip(chil(1), chil(2))]) == dec(adj(chi["3"])))

# 5. orders of the type-E groups (Sigma(n x 3) has order 3n by the naming convention)
orders = {"Sigma(60)": 60, "Sigma(60)xZ3": 180, "Sigma(168)": 168, "Sigma(168)xZ3": 504, "Sigma(36x3)": 108,
          "Sigma(72x3)": 216, "Sigma(216x3)": 648, "Sigma(360x3)": 1080}
div60 = sorted(k for k, n in orders.items() if n % 60 == 0)
check("type-E orders divisible by |A5| = 60: Sigma(360x3), Sigma(60), Sigma(60)xZ3",
      div60 == ["Sigma(360x3)", "Sigma(60)", "Sigma(60)xZ3"])

# 6. SU(3) irreps V(p,q) restricted to SO(3) (real embedding: a rotation by theta has eigenvalues t, 1, 1/t on C^3)
#    and then to the icosahedral A5 along sigma = 3 (sigma = 3' swaps 3 <-> 3').  Exact: Schur polynomial
#    s_(p+q, q, 0)(t, 1, 1/t) as a Laurent polynomial; the SO(3) content is n_L = c_L - c_{L+1}.
from sympy import symbols, Matrix, cancel, Poly, expand
t = symbols("t")
def schur3(lam):
    xs = [t, Integer(1), 1 / t]
    num = Matrix(3, 3, lambda i, j: xs[i] ** (lam[j] + 2 - j)).det()
    den = Matrix(3, 3, lambda i, j: xs[i] ** (2 - j)).det()
    return expand(cancel(num / den))
def a5_of(Lcontent):
    tot = {k: 0 for k in chi}
    for L, n in Lcontent.items():
        for k, v in expect[L].items():
            tot[k] += n * v
    return tot
table = {}
for (pp, qq) in [(1, 0), (2, 0), (1, 1), (3, 0), (2, 1), (4, 0), (2, 2), (3, 1), (5, 0), (3, 3), (6, 0)]:
    f = Poly(expand(schur3((pp + qq, qq, 0)) * t ** (pp + qq)), t)        # shift to a polynomial
    c = {m - (pp + qq): f.coeff_monomial(t ** m) for m in range(0, 2 * (pp + qq) + 1)}
    Lc = {L: c.get(L, 0) - c.get(L + 1, 0) for L in range(0, pp + qq + 1)}
    Lc = {L: int(n) for L, n in Lc.items() if n}
    assert all(n > 0 for n in Lc.values()), "negative SO(3) multiplicity"
    dim = int(sum(n * (2 * L + 1) for L, n in Lc.items()))
    a5 = a5_of(Lc)
    table[(pp, qq)] = (dim, Lc, a5)
    txt = " + ".join((f"{int(n)}*" if n > 1 else "") + k for k, n in a5.items() if n)
    print(f"     V({pp},{qq}) dim {dim:2d}  SO(3) L-content {Lc}  ->  A5 (sigma=3): {txt}")
check("V(1,0) = 3 restricts to L=1 -> 3", table[(1, 0)][1] == {1: 1})
check("V(2,0) = Sym^2 C^3 -> L=0,2 -> 1+5", table[(2, 0)][1] == {0: 1, 2: 1})
check("V(1,1) = 8 -> L=1,2 -> 3+5", table[(1, 1)][1] == {1: 1, 2: 1} and table[(1, 1)][2]["3"] == 1 and table[(1, 1)][2]["5"] == 1)
check("dimensions match Weyl: 3,6,8,10,15,15,27,24,21,64,28",
      [table[k][0] for k in [(1,0),(2,0),(1,1),(3,0),(2,1),(4,0),(2,2),(3,1),(5,0),(3,3),(6,0)]] == [3,6,8,10,15,15,27,24,21,64,28])

print("ALL CHECKS PASSED (sandbox, exact)" if ok else "SOME CHECKS FAILED")
sys.exit(0 if ok else 1)
