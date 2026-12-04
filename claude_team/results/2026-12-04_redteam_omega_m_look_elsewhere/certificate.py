#!/usr/bin/env python3
"""Certificate for redteam.omega_m_look_elsewhere (P5.1, red team).

Exact rational arithmetic only (fractions.Fraction and integer matrices; standard library).
Exits non-zero on the first failed check and prints what it proved.

  A. The 4:9 split re-derived on the G13 of newtons_cathedral/graph.py:
     spectrum 0^1 3^2 5^6 7^2 9^1 13^1 (ranks of L - lambda I over Q);
     the archived K4 block (0,3,3,5) is not a union of eigenspaces;
     G13 is the cone over C6[2K1] (hexagon with every vertex doubled into twins), not the icosahedron;
     |Aut(G13)| = 768 = 2^8 * 3, so every homomorphism A5 -> Aut(G13) is trivial;
     the lambda = 5 eigenspace (dim 6) is irreducible under Aut(G13) (<chi,chi> = 1),
     so no automorphism-invariant line in it exists and the K4 block is a choice from an RP^5 family.
  B. The three Omega_m closed forms the archive carries: 4/13, (4/13)(1 + 2/81) = 332/1053, 6/19.
  C. Look-elsewhere: declared rule families on declared skeletons, enumerated completely, with
     counts, covering radius and hit probability on the window W = [1/5, 2/5].
  D. Final comparison only: published bands (Planck 2018, DESI DR2). No measured value enters A-C.
"""
from __future__ import annotations

import itertools
import sys
from fractions import Fraction as Fr


def need(cond: bool, msg: str) -> None:
    if not cond:
        print(f"FAIL: {msg}")
        sys.exit(1)


def dec(x: Fr, n: int = 6) -> str:
    return f"{float(x):.{n}f}"


# ───────────────────────── Part A: the 4:9 split on G13 ─────────────────────────
D = 3
N = D * D + D + 1          # 13
V = 12
OFFSETS = (1, 5, 7, 11)    # newtons_cathedral/graph.py _RING_OFFSETS


def g13_adjacency() -> list[list[int]]:
    """Exact copy of newtons_cathedral.graph.adjacency() in integers."""
    A = [[0] * N for _ in range(N)]
    for i in range(1, N):
        A[0][i] = A[i][0] = 1
    for i in range(1, N):
        for k in OFFSETS:
            j = (i - 1 + k) % V + 1
            A[i][j] = A[j][i] = 1
    return A


def rank_q(M: list[list[Fr]]) -> int:
    M = [[Fr(x) for x in row] for row in M]
    rows, cols, r = len(M), len(M[0]), 0
    for c in range(cols):
        p = next((i for i in range(r, rows) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(rows):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r


def matmul(X, Y):
    n, m, p = len(X), len(Y), len(Y[0])
    return [[sum(X[i][k] * Y[k][j] for k in range(m)) for j in range(p)] for i in range(n)]


def shifted(L, lam):
    return [[L[i][j] - (lam if i == j else 0) for j in range(N)] for i in range(N)]


A = g13_adjacency()
deg = [sum(r) for r in A]
L = [[(deg[i] if i == j else 0) - A[i][j] for j in range(N)] for i in range(N)]
need(all(A[i][j] == A[j][i] for i in range(N) for j in range(N)), "adjacency symmetric")
need(deg[0] == 12 and all(d == 5 for d in deg[1:]), "degrees: centre 12, ring vertices 5")
need(sum(deg) // 2 == 36, "36 edges")

SPEC = {0: 1, 3: 2, 5: 6, 7: 2, 9: 1, 13: 1}
for lam, m in SPEC.items():
    need(N - rank_q(shifted(L, lam)) == m, f"multiplicity of {lam} is {m}")
need(sum(SPEC.values()) == N, "multiplicities exhaust the 13 dimensions (L symmetric, so diagonalisable)")
prod = [[1 if i == j else 0 for j in range(N)] for i in range(N)]
for lam in SPEC:
    prod = matmul(prod, shifted(L, lam))
need(all(x == 0 for row in prod for x in row), "minimal polynomial x(x-3)(x-5)(x-7)(x-9)(x-13) annihilates L")
print("A1 PASS  G13 Laplacian spectrum (exact): 0^1 3^2 5^6 7^2 9^1 13^1, trace 72")

# Unions of complete eigenspaces of dimension 4 (the only spectrally canonical 4-blocks).
eig = sorted(SPEC)
unions4 = [s for r in range(1, len(eig) + 1) for s in itertools.combinations(eig, r)
           if sum(SPEC[x] for x in s) == 4]
need(len(unions4) == 7, "exactly 7 unions of complete eigenspaces have dimension 4")
need(all(5 not in s for s in unions4), "none of them contains lambda = 5")
K4_ARCHIVE = (0, 3, 3, 5)  # newtons_cathedral/sectors.py K4_EIGENVALUES
union_multisets = [tuple(sorted(x for x in s for _ in range(SPEC[x]))) for s in unions4]
need(K4_ARCHIVE not in union_multisets, "archived K4 block (0,3,3,5) is not a union of eigenspaces")
sizes = {sum(SPEC[x] for x in s) for r in range(1, len(eig)) for s in itertools.combinations(eig, r)}
need(sizes == set(range(1, N)), "unions of complete eigenspaces realise every dimension 1..12")
print("A2 PASS  unions of complete eigenspaces realise every fraction k/13, k = 1..12: the spectrum does not prefer 4/13")
print(f"         the 7 spectrally canonical 4-blocks are {unions4}; the archived K4 = (0,3,3,5) is none of them:")
print("         it takes 1 of the 6 dimensions of E_5, so the 4-blocks with spectrum (0,3,3,5) are E_0+E_3+l, l in P(E_5) = RP^5")

# Structure: ring vertices i and i+6 are twins; the quotient is the hexagon C6.
ring = range(1, N)
nb = {i: frozenset(j for j in range(N) if A[i][j]) for i in range(N)}
twin = {i: (i - 1 + 6) % V + 1 for i in ring}
need(all(nb[i] == nb[twin[i]] for i in ring), "ring vertices i and i+6 have identical neighbourhoods (twins)")
pairs = sorted({tuple(sorted((i, twin[i]))) for i in ring})
need(len(pairs) == 6, "six twin pairs")
qadj = {a: {b for b in range(6) if b != a and A[pairs[a][0]][pairs[b][0]]} for a in range(6)}
need(all(len(qadj[a]) == 2 for a in range(6)), "quotient graph is 2-regular")
need(all(A[pairs[a][s]][pairs[b][t]] == (1 if b in qadj[a] else 0)
         for a in range(6) for b in range(6) if a != b for s in range(2) for t in range(2)),
     "pairs are joined completely or not at all (lexicographic product)")
seen, cur, prev = [0], 0, None
while True:
    nxt = [b for b in qadj[cur] if b != prev][0]
    if nxt == 0:
        break
    seen.append(nxt)
    prev, cur = cur, nxt
need(len(seen) == 6, "quotient is a single 6-cycle")
need(all(sum(A[i][j] for j in ring) == 4 for i in ring), "ring is 4-regular (the icosahedron is 5-regular)")
print("A3 PASS  G13 = cone over C6[2K1] (hexagon with doubled vertices); its ring is 4-regular, not the icosahedron")


# Automorphism group by exact backtracking.
def automorphisms(Adj):
    n = len(Adj)
    dg = [sum(r) for r in Adj]
    order = [0] + list(range(1, n))
    perm, used, out = [-1] * n, [False] * n, []

    def bt(t):
        if t == n:
            out.append(tuple(perm))
            return
        v = order[t]
        for w in range(n):
            if used[w] or dg[w] != dg[v]:
                continue
            if all(Adj[v][u] == Adj[w][perm[u]] for u in order[:t]):
                perm[v], used[w] = w, True
                bt(t + 1)
                perm[v], used[w] = -1, False

    bt(0)
    return out


AUT = automorphisms(A)
need(len(AUT) == 768, "|Aut(G13)| = 768")
need(len(set(AUT)) == 768, "automorphisms distinct")
need(all(A[g[i]][g[j]] == A[i][j] for g in AUT[:: 37] for i in range(N) for j in range(N)),
     "sampled automorphisms preserve adjacency (all are, by construction)")
need(768 == 2 ** 8 * 3 and 768 % 5 != 0 and 768 % 60 != 0, "768 = 2^8*3 is prime to 5")
print("A4 PASS  |Aut(G13)| = 768 = 2^8*3 = 2^6*|D6|; no element of order 5, so every homomorphism A5 -> Aut(G13) is trivial")
print("         (A5 is simple of order 60 and 60 does not divide 768): the 'A5 sector' is not a symmetry of G13")

# Spectral projector onto E_5 and the character of Aut(G13) on it.
I13 = [[Fr(1 if i == j else 0) for j in range(N)] for i in range(N)]
P5 = I13
for mu in SPEC:
    if mu != 5:
        P5 = matmul(P5, [[Fr(L[i][j] - (mu if i == j else 0), 5 - mu) for j in range(N)] for i in range(N)])
need(matmul(P5, P5) == P5, "P5 idempotent")
need(sum(P5[i][i] for i in range(N)) == 6, "tr P5 = 6")
need(matmul([[Fr(x) for x in row] for row in L], P5) == [[5 * x for x in row] for row in P5], "L P5 = 5 P5")
chi = [sum(P5[i][g[i]] for i in range(N)) for g in AUT]
inner = sum(c * c for c in chi) / len(AUT)
fixed = sum(chi) / len(AUT)
need(inner == 1, "<chi_E5, chi_E5> = 1: E_5 is absolutely irreducible under Aut(G13)")
need(fixed == 0, "no Aut(G13)-fixed vector in E_5")
# E_5 is exactly the twin-antisymmetric functions on the ring.
for a, b in pairs:
    v = [Fr(0)] * N
    v[a], v[b] = Fr(1), Fr(-1)
    need(all(sum(Fr(L[i][j]) * v[j] for j in range(N)) == 5 * v[i] for i in range(N)),
         "twin-antisymmetric vector e_i - e_(i+6) is a lambda = 5 eigenvector")
print("A5 PASS  E_5 = span{e_i - e_(i+6)} (twin-antisymmetric), dim 6, irreducible under Aut(G13): <chi,chi> = 1, fixed space 0")
print("         => no automorphism-invariant line in E_5; the archived 4:9 cut is a declared choice, not spectral or symmetric")

# ───────────────────────── Part B: the archive's Omega_m closed forms ─────────────────────────
GAMMA = Fr(1, D ** (D + 1))                    # 1/81, newtons_cathedral/foundations.py
OM_BARE = Fr(D + 1, N)                         # 4/13, sectors.py OMEGA_M_BARE
OM_GAMMA = OM_BARE * (1 + 2 * GAMMA)           # cosmology.py OMEGA_M, docs/DERIVATION.md
OM_RESP = Fr(6, 19)                            # v61 response_cosmology_certificate, docs/CLOSURE_LEDGER.md s.12
need(GAMMA == Fr(1, 81) and OM_BARE == Fr(4, 13), "gamma = 1/81, bare = 4/13")
need(OM_GAMMA == Fr(332, 1053), "(4/13)(1+2/81) = 332/1053")
need(OM_GAMMA - OM_BARE == Fr(8, 1053), "dressing shift = 8/1053")
need(OM_RESP - OM_GAMMA == Fr(10, 20007), "6/19 - 332/1053 = 10/20007")
need(len({OM_BARE, OM_GAMMA, OM_RESP}) == 3, "three distinct values")
need(Fr(9, 13) == 1 - OM_BARE and Fr(13, 19) == 1 - OM_RESP, "Omega_Lambda = 1 - Omega_m in both conventions")
print(f"B  PASS  archive Omega_m forms: 4/13 = {dec(OM_BARE)}, 332/1053 = {dec(OM_GAMMA)}, 6/19 = {dec(OM_RESP)} (pairwise distinct)")

# ───────────────────────── Part C: look-elsewhere enumeration ─────────────────────────
q = D + 2
G = (D + 1) * D * q
S10 = sorted({D, D + 1, q, 6, D * D, G // q, N, G // D, G // 2, G})    # 3,4,5,6,9,12,13,20,30,60
S7 = sorted({D, q, G // q, G // 2, G // D, G, N})                      # foundations.cathedral_integers()
need(S10 == [3, 4, 5, 6, 9, 12, 13, 20, 30, 60], "skeleton S10")
need(S7 == [3, 5, 12, 13, 20, 30, 60], "skeleton S7")
KS = (-2, -1, 1, 2)
W_LO, W_HI = Fr(1, 5), Fr(2, 5)


def families(S):
    """Return (F1, F2) as dicts value -> first formula producing it, values in (0,1)."""
    f1: dict[Fr, str] = {}
    for a, b in itertools.product(S, S):
        if a < b:
            f1.setdefault(Fr(a, b), f"{a}/{b}")
        f1.setdefault(Fr(a, a + b), f"{a}/({a}+{b})")
    f2 = dict(f1)
    for r, form in list(f1.items()):
        for k in KS:
            x = r * (1 + k * GAMMA)
            if 0 < x < 1:
                f2.setdefault(x, f"({form})(1{k:+d}g)")
    return f1, f2


def covering_radius(vals, lo, hi):
    v = sorted(vals)
    best = max(min(abs(lo - c) for c in v), min(abs(hi - c) for c in v))
    for c0, c1 in zip(v, v[1:]):
        m = (c0 + c1) / 2
        if lo <= m <= hi:
            best = max(best, (c1 - c0) / 2)
    return best


def hit_probability(vals, sigma, lo, hi):
    iv = sorted((max(lo, c - sigma), min(hi, c + sigma)) for c in vals if c + sigma >= lo and c - sigma <= hi)
    total, cur_l, cur_r = Fr(0), None, None
    for l, r in iv:
        if cur_r is None or l > cur_r:
            if cur_r is not None:
                total += cur_r - cur_l
            cur_l, cur_r = l, r
        else:
            cur_r = max(cur_r, r)
    if cur_r is not None:
        total += cur_r - cur_l
    return total / (hi - lo)


F1, F2 = families(S10)
need(OM_BARE in F1 and OM_RESP in F1 and OM_GAMMA in F2, "all three archive values are produced by the declared rules")
need(OM_GAMMA not in F1, "332/1053 needs the gamma dressing")
print(f"C0 PASS  rules reproduce the archive: 4/13 = {F1[OM_BARE]}, 6/19 = {F1[OM_RESP]}, 332/1053 = {F2[OM_GAMMA]}")

SIGMAS = (Fr(1, 100), Fr(1, 200), Fr(1, 500), Fr(1, 1000))
summary = {}
for sname, S in (("S10", S10), ("S7", S7)):
    f1, f2 = families(S)
    for fname, fam in (("F1", f1), ("F2", f2)):
        vals = list(fam)
        inW = [x for x in vals if W_LO <= x <= W_HI]
        rho = covering_radius(vals, W_LO, W_HI)
        ph = [hit_probability(vals, s, W_LO, W_HI) for s in SIGMAS]
        need(hit_probability(vals, rho, W_LO, W_HI) == 1, f"{sname}/{fname}: P_hit(rho) = 1 (every x in W within rho)")
        need(hit_probability(vals, rho - Fr(1, 10 ** 6), W_LO, W_HI) < 1, f"{sname}/{fname}: rho is sharp")
        summary[(sname, fname)] = (len(vals), len(inW), rho, ph)
        print(f"C1 {sname}/{fname}: {len(vals):4d} distinct values in (0,1), {len(inW):3d} in W=[1/5,2/5]; "
              f"covering radius on W = {rho} = {dec(rho, 5)}; "
              + "P_hit(sigma) = " + ", ".join(f"{dec(s, 3)}:{dec(p, 3)}" for s, p in zip(SIGMAS, ph)))

# Pinned exact outcomes (regression guard for the classification above).
PIN = {("S10", "F1"): (77, 19, Fr(1, 72)), ("S10", "F2"): (384, 91, Fr(43, 5832)),
       ("S7", "F1"): (49, 13, Fr(1, 48)), ("S7", "F2"): (245, 60, Fr(47, 3888))}
for key, (n_all, n_w, rho) in PIN.items():
    got = summary[key]
    need((got[0], got[1], got[2]) == (n_all, n_w, rho), f"pinned counts/covering radius for {key}: got {got[:3]}")
print("C2 PASS  pinned counts and covering radii reproduced")

# The gamma ladder around 4/13: rungs (4/13)(1 + k/81).
ladder = {k: OM_BARE * (1 + k * GAMMA) for k in range(-4, 5)}
need(all(ladder[k + 1] - ladder[k] == Fr(4, 1053) for k in range(-4, 4)), "ladder step 4/1053")
print(f"C3 PASS  gamma ladder (4/13)(1+k/81), step 4/1053 = {dec(Fr(4, 1053), 5)}: "
      + ", ".join(f"k={k}:{dec(v, 5)}" for k, v in ladder.items()))

# ───────────────────────── Part D: final comparison (measured values, comparison only) ─────────────────────────
BANDS = {
    "Planck 2018 (1807.06209 abstract)": (Fr(315, 1000), Fr(7, 1000)),
    "DESI DR2 BAO (2503.14738 eq.17)": (Fr(2975, 10000), Fr(86, 10000)),
    "DESI DR2+CMB (2503.14738 eq.21)": (Fr(3027, 10000), Fr(36, 10000)),
}
for bname, (mu, sig) in BANDS.items():
    zs = {nm: (x - mu) / sig for nm, x in (("4/13", OM_BARE), ("332/1053", OM_GAMMA), ("6/19", OM_RESP))}
    in1 = sorted(x for x in F1 if abs(x - mu) <= sig)
    in2 = sorted(x for x in F2 if abs(x - mu) <= sig)
    kbest = min(ladder, key=lambda k: abs(ladder[k] - mu))
    ph1 = hit_probability(list(F1), sig, W_LO, W_HI)
    ph2 = hit_probability(list(F2), sig, W_LO, W_HI)
    print(f"D  {bname}: {dec(mu, 4)} +/- {dec(sig, 4)}")
    print("     z: " + ", ".join(f"{nm} {float(z):+.3f}" for nm, z in zs.items()))
    print(f"     S10/F1 values within 1 sigma: {len(in1)} -> " + ", ".join(f"{F1[x]}={dec(x, 4)}" for x in in1))
    print(f"     S10/F2 values within 1 sigma: {len(in2)}; best ladder rung k={kbest} at z={float((ladder[kbest] - mu) / sig):+.3f}")
    print(f"     P_hit(sigma={dec(sig, 4)}) on W: F1 {dec(ph1, 3)}, F2 {dec(ph2, 3)}")
    need(len(in2) >= 1, "at least one dressed candidate within 1 sigma (look-elsewhere: guaranteed when sigma >= covering radius)")

print("PASS redteam.omega_m_look_elsewhere: all exact checks hold")
