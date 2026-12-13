#!/usr/bin/env python3
"""s1 · P1.4 · CLASSIFICATION certificate: Peter-Weyl form of EVERY right-translation block on the 15 sector of the
Q55 Hopf sheets (the Y_1 LEMMA's remark, executed and extended from one edge to all 120 icosians).

Objects (Q55 conventions, as in s1.hopf_y1_sheet_isomorphism).  2I = the 120 archived icosians
(research_archive/2026-11-12_hopf_charged_carrier/hopf_charged_carrier.py, run unmodified, made exact).
(R_g f)(q) = f(q g) is right translation, (lam_h f)(q) = f(h^-1 q) left translation (the A5 action on even sheets).
z = the archived fibre generator (Re z = phi/2, order 10).  V_n = {f : f(q z) = zeta^-n f(q)}, zeta = e^{2 pi i/10}.
C_phi = the 12 icosians with Re = phi/2 (the 600-cell edges at 1), A = sum_{c in C_phi} R_c (Q55's A_600),
L_600 = 12 - A, E15 = ker(L_600 - 15) = ker(A + 3), V_n^15 = E15 in V_n.

The A5 irrep 4 is built NATIVELY and with no choice: the 30 order-4 icosians fall into exactly five Q8 subgroups
(orthogonal frames of 2-fold axes); 2I permutes them by conjugation (kernel {+-1}, image A5); rho_4 = that
permutation representation minus the constants.  z acts as a 5-cycle; labelling the five Q8's along it
(a_j = z^j a_0 z^-j) gives the Hopf-weight vectors W_k = sum_j omega^{-kj} e_j (omega = e^{2 pi i/5} = zeta^2,
k = 1..4), rho(z) W_k = omega^k W_k.  Matrix coefficients F_{u,k}(q) = <e_u | rho(q) | W_k> = omega^{-k pi_q^-1(u)}.
S_{k'k}(g) = <W_k' | rho(g) | W_k> = sum_{j in Z5} omega^{k' pi_g(j) - k j}  (a 5-term exponential sum; D = S/5).

Parts
  A  anchor: archived 2I, exact quaternion product, z, C_phi a conjugacy class.
  B  the five Q8 subgroups and the conjugation action: a homomorphism 2I -> A5 < S5 with kernel {+-1}; z a 5-cycle;
     the 4 = (perm - 1) is irreducible (sum |chi|^2 = |2I|).
  C  PETER-WEYL, executed: F_{u,k} lies in V_n with n = -2k mod 10 and in E15 (A F = -3 F); dim E15 = 16 (exact rank);
     the Gram matrix is 150 delta - 30 J for every k and 0 across k, so span F = E15 and each V_n^15 (n = +-2, +-4)
     is spanned by the 5 functions F_{u,k(n)}; lam_h F_{u,k} = F_{pi_h(u),k}, so J_{k'k}: F_{u,k} -> F_{u,k'} is an
     A5-equivariant isometry V_n^15 -> V_n'^15.
  D  THE BLOCK IDENTITY for all 120 g: 5 R_g F_{u,k} = sum_{k'} S_{k'k}(g) F_{u,k'} (vector identity on C(2I)), hence
     P_n' R_g P_n = (S_{k'k}(g)/5) J_{k'k} on V_n^15 and (P_n'R_gP_n)^dag (P_n'R_gP_n) = lambda_g(n->n')/25 . 1 with
     lambda_g(n -> n') = |S_{k'k}(g)|^2 in Z[phi]; unitarity (rows and columns sum to 25) and reality
     (lambda(-n -> -n') = lambda(n -> n')) for every g.
  E  CLASSIFICATION by the <z> double cosets: exactly four (sizes 10, 10, 50, 50); lambda_g is constant on each; the
     four tables are 25 delta (the fibre), 25 delta(n' = -n) (the dihedral coset), and two three-value tables that
     differ by n' -> -n'.  The 10 non-fibre 600-cell edges at 1 lie in ONE generic coset, whose table is exactly the
     Y_1 LEMMA's (5 for n' = +-n, 5/phi^2 same sign, 5 phi^2 opposite sign): the Y_1 table is a property of the
     A5 irrep 4 and of the double coset, read off a 5-term exponential sum.
  F  the closed form: for the base edge, pi_s and the exponent multisets of every S_{k'k}(s).
No fitted or measured input, no random matrix.  delta* and delta_cl do not enter.  Nothing from the source (H64, H8,
faces) is used.  Exits non-zero on any failure.  Run from this folder: python certificate.py
"""
import contextlib
import io
import math
import runpy
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np

T0 = time.time()
ROOT = Path(__file__).resolve().parents[3]
ARCH = ROOT / "research_archive/2026-11-12_hopf_charged_carrier/hopf_charged_carrier.py"
NCHK = 0
FAILS = []


def check(cond, msg):
    global NCHK
    NCHK += 1
    print(("  ok    " if cond else "  FAIL  ") + msg)
    if not cond:
        FAILS.append(msg)


# ---------------------------------------------------------------------------------------------------- A. anchor
print("A  archived original hopf_charged_carrier.py -> exact 2I (as in P1.4a-e and the Y_1 LEMMA)")
with contextlib.redirect_stdout(io.StringIO()):
    DAT = runpy.run_path(str(ARCH))
Gf = np.asarray(DAT["G"], dtype=float)
multA = np.asarray(DAT["mult"], dtype=np.int64)
ziA = [int(t) for t in DAT["zi"]]
N = 120
S5F = 5 ** 0.5
PHIF = (1 + S5F) / 2
CAND = {(0, 0): 0.0, (2, 0): 0.5, (-2, 0): -0.5, (4, 0): 1.0, (-4, 0): -1.0,
        (1, 1): PHIF / 2, (-1, -1): -PHIF / 2, (-1, 1): 1 / (2 * PHIF), (1, -1): -1 / (2 * PHIF)}


def exact_coord(x):
    hits = [k for k, v in CAND.items() if abs(v - x) < 1e-9]
    assert len(hits) == 1, x
    return hits[0]


EX = [tuple(exact_coord(float(c)) for c in row) for row in Gf]     # coordinate (a, b) = (a + b sqrt5)/4


def zm5(x, y):
    return (x[0] * y[0] + 5 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def qprod(p, q):
    s = lambda *t: (sum(u[0] for u in t), sum(u[1] for u in t))      # noqa: E731
    n = lambda u: (-u[0], -u[1])                                      # noqa: E731
    a, b = p, q
    raw = (s(zm5(a[0], b[0]), n(zm5(a[1], b[1])), n(zm5(a[2], b[2])), n(zm5(a[3], b[3]))),
           s(zm5(a[0], b[1]), zm5(a[1], b[0]), zm5(a[2], b[3]), n(zm5(a[3], b[2]))),
           s(zm5(a[0], b[2]), zm5(a[2], b[0]), zm5(a[3], b[1]), n(zm5(a[1], b[3]))),
           s(zm5(a[0], b[3]), zm5(a[3], b[0]), zm5(a[1], b[2]), n(zm5(a[2], b[1]))))
    assert all(c[0] % 4 == 0 and c[1] % 4 == 0 for c in raw)
    return tuple((c[0] // 4, c[1] // 4) for c in raw)


IDX = {e: i for i, e in enumerate(EX)}
check(len(IDX) == N and all((sum(zm5(c, c)[0] for c in e), sum(zm5(c, c)[1] for c in e)) == (16, 0) for e in EX),
      "the 120 archived icosians are distinct exact unit quaternions with coordinates in Z[sqrt5]/4")
check(all(IDX.get(qprod(EX[i], EX[j]), -1) == multA[i, j] for i in range(N) for j in range(N)),
      "the archived multiplication table is the exact quaternion product (14400 entries): G = 2I")
M = [[int(multA[i, j]) for j in range(N)] for i in range(N)]      # plain Python ints from here on
ONE = IDX[((4, 0), (0, 0), (0, 0), (0, 0))]
MONE = IDX[((-4, 0), (0, 0), (0, 0), (0, 0))]
INV = [next(h for h in range(N) if M[g][h] == ONE) for g in range(N)]
z = ziA[1]
check(EX[z][0] == (1, 1) and ziA[0] == ONE and all(M[ziA[k]][z] == ziA[(k + 1) % 10] for k in range(10))
      and len(set(ziA)) == 10 and ziA[5] == MONE, "archived zi = <z>: Re z = phi/2, z^k in order, order 10, z^5 = -1")
CPHI = [i for i in range(N) if EX[i][0] == (1, 1)]
check(len(CPHI) == 12 and all(sorted(M[M[g][c]][INV[g]] for c in CPHI) == CPHI for g in range(N)),
      "C_phi (the 12 icosians with Re = phi/2, the 600-cell edges at 1) is a conjugacy class")
ZPOW = set(ziA)

# ------------------------------------------------------------------------- B. the five Q8's and the 5-point action
print("B  the five Q8 subgroups of 2I and the conjugation action (the A5 irrep 4, built with no choice)")
IM = [i for i in range(N) if EX[i][0] == (0, 0)]
NEG = [M[MONE][i] for i in range(N)]
check(len(IM) == 30 and all(M[i][i] == MONE for i in IM), "exactly 30 icosians have Re = 0, all with x^2 = -1")
PERP = {a: [b for b in IM if EX[M[a][b]][0] == (0, 0)] for a in IM}
check(all(len(PERP[a]) == 4 for a in IM),
      "each of them anticommutes with exactly 4 others (one orthogonal pair of 2-fold axes, both signs)")
Q8S = []
_seen = set()
for a in IM:
    if a in _seen:
        continue
    grp = frozenset([ONE, MONE, a, NEG[a]] + PERP[a])
    Q8S.append(grp)
    _seen |= grp - {ONE, MONE}
check(len(Q8S) == 5 and all(len(g) == 8 for g in Q8S) and sorted(_seen) == IM
      and all(M[x][y] in g for g in Q8S for x in g for y in g),
      "the 30 order-4 icosians fall into exactly five Q8 subgroups (a canonical 5-set: no choice is made)")
QOF = {x: t for t, g in enumerate(Q8S) for x in g if x not in (ONE, MONE)}


def conj_perm(g):
    return tuple(QOF[M[M[g][next(x for x in sorted(grp) if x not in (ONE, MONE))]][INV[g]]] for grp in Q8S)


PERM = [conj_perm(g) for g in range(N)]
check(all(frozenset(M[M[g][x]][INV[g]] for x in Q8S[t]) == Q8S[PERM[g][t]] for g in range(N) for t in range(5)),
      "conjugation by every icosian maps each Q8 onto a Q8: a permutation action of 2I on the five")
check(all(PERM[M[g][h]][t] == PERM[g][PERM[h][t]] for g in range(N) for h in range(N) for t in range(5)),
      "g -> PERM[g] is a homomorphism (all 14400 products)")


def parity(p):
    p, sgn, seen = list(p), 1, set()
    for i in range(len(p)):
        if i in seen:
            continue
        j, ln = i, 0
        while j not in seen:
            seen.add(j)
            j = p[j]
            ln += 1
        sgn *= (-1) ** (ln - 1)
    return sgn


KER = [g for g in range(N) if PERM[g] == tuple(range(5))]
check(sorted(KER) == sorted([ONE, MONE]) and len(set(PERM)) == 60 and all(parity(p) == 1 for p in PERM),
      "kernel {+-1}, image = 60 distinct even permutations: 2I/{+-1} = A5 acting on the five Q8's")
cz = PERM[z]
orbit = [0]
for _ in range(4):
    orbit.append(cz[orbit[-1]])
check(sorted(orbit) == list(range(5)) and cz[orbit[-1]] == 0,
      "z permutes the five Q8's as one 5-cycle (no fixed frame)")
LAB = {t: j for j, t in enumerate(orbit)}                      # a_j = z^j a_0 z^-j,  a_0 = the Q8 of the first archived x
PI = [tuple(LAB[PERM[g][orbit[j]]] for j in range(5)) for g in range(N)]  # pi_g(j): g a_j g^-1 = a_{pi_g(j)}
PIINV = [tuple(sorted(range(5), key=lambda j, p=p: p[j])) for p in PI]
check(PI[z] == (1, 2, 3, 4, 0), "relabelled along z: pi_z(j) = j + 1 mod 5")
chi4 = [sum(1 for j in range(5) if PI[g][j] == j) - 1 for g in range(N)]
check(sum(c * c for c in chi4) == N, "the 4 = (5-point permutation rep) - 1 is irreducible: sum_g chi(g)^2 = 120 = |2I|")
check(chi4[z] == -1 and all(chi4[c] == -1 for c in CPHI), "chi_4 = -1 on z and on every 600-cell edge at 1")

# --------------------------------------------------------------------------------------------- Z[omega] arithmetic
# an element of Z[omega] (omega = e^{2 pi i/5}) is a 5-tuple of ints c with value sum_a c_a omega^a; canonical form
# subtracts c_4 (1 + omega + ... + omega^4 = 0); all products are exact integer convolutions.


def canon(v):
    return tuple(int(v[a]) - int(v[4]) for a in range(5))


def mono(e, c=1):
    v = [0] * 5
    v[e % 5] = c
    return tuple(v)


def zw_add(*vs):
    return tuple(sum(v[a] for v in vs) for a in range(5))


def zw_mul(u, v):
    w = [0] * 5
    for a in range(5):
        if u[a]:
            for b in range(5):
                w[(a + b) % 5] += u[a] * v[b]
    return tuple(w)


def zw_rot(v, e):                       # omega^e * v
    return tuple(v[(a - e) % 5] for a in range(5))


def zw_conj(v):
    return tuple(v[(-a) % 5] for a in range(5))


def to_phi(v):
    """exact a + b phi for a REAL element of Z[omega] (asserts reality); omega + omega^4 = phi - 1, omega^2 + omega^3 = -phi"""
    assert canon(zw_add(v, tuple(-x for x in zw_conj(v)))) == (0,) * 5, v
    s = [Fraction(v[a] + v[(-a) % 5], 2) for a in range(5)]
    return (s[0] - s[1], s[1] - s[2])


def phistr(ab):
    a, b = ab
    return f"{a}{'+' if b >= 0 else '-'}{abs(b)}phi"


# ------------------------------------------------------------------------------------------ C. Peter-Weyl, executed
print("C  Peter-Weyl for the irrep 4: the matrix coefficients F_{u,k} span E15 = ker(L_600 - 15)")
KS = (1, 2, 3, 4)
NOFK = {k: (-2 * k) % 10 for k in KS}                       # F_{u,k} in V_n, n = -2k mod 10
KOFN = {n: k for k, n in NOFK.items()}
EF = {(u, k): [(-k * PIINV[q][u]) % 5 for q in range(N)] for u in range(5) for k in KS}   # F_{u,k}(q) = omega^EF
check(all(EF[u, k][M[q][z]] == (EF[u, k][q] + k) % 5 for u in range(5) for k in KS for q in range(N)),
      "R_z F_{u,k} = omega^k F_{u,k} = zeta^{-n} F_{u,k} with n = -2k mod 10: k = 1,2,3,4 -> n = -2, -4, +4, +2")
check(all(EF[u, k][M[q][MONE]] == EF[u, k][q] for u in range(5) for k in KS for q in range(N)),
      "R_{-1} = 1 on every F_{u,k} (even sheets)")
okA = True
for u in range(5):
    for k in KS:
        for q in range(N):
            lhs = [0] * 5
            for c in CPHI:
                lhs[EF[u, k][M[q][c]]] += 1
            okA &= canon(lhs) == canon(mono(EF[u, k][q], -3))
check(okA, "A F_{u,k} = -3 F_{u,k} for all 20 (u, k) (vector identities on C(2I)): every F_{u,k} lies in E15")


def int_rank(rows):
    """exact rank over Q of an integer matrix: python-flint's fmpz_mat when installed, else fraction-free elimination
    with Python ints and math.gcd content removal (no fixed-width integer anywhere)"""
    try:
        import flint
        return int(flint.fmpz_mat([list(map(int, r)) for r in rows]).rank())
    except ImportError:
        pass
    A_ = [list(map(int, r)) for r in rows]
    nr, nc, r = len(A_), len(A_[0]), 0
    for c in range(nc):
        piv = next((i for i in range(r, nr) if A_[i][c] != 0), None)
        if piv is None:
            continue
        A_[r], A_[piv] = A_[piv], A_[r]
        for i in range(nr):
            if i != r and A_[i][c] != 0:
                f, g = A_[i][c], A_[r][c]
                A_[i] = [g * x - f * y for x, y in zip(A_[i], A_[r])]
                cont = 0
                for x in A_[i]:
                    cont = math.gcd(cont, x)
                if cont > 1:
                    A_[i] = [x // cont for x in A_[i]]
        r += 1
    return r


Amat = [[0] * N for _ in range(N)]                            # (A f)(q) = sum_c f(q c): row q has 1 at column q c
for q in range(N):
    for c in CPHI:
        Amat[q][M[q][c]] += 1
rkA3 = int_rank([[Amat[i][j] + (3 if i == j else 0) for j in range(N)] for i in range(N)])
check(rkA3 == 104, f"rank(A + 3) = {rkA3} over Q (exact): dim E15 = 16 = 4^2, the size of the 4-isotypic block")
gram_ok, cross_ok = True, True
for k in KS:
    for kp in KS:
        for u in range(5):
            for v in range(5):
                acc = [0] * 5
                for q in range(N):
                    acc[(EF[v, kp][q] - EF[u, k][q]) % 5] += 1
                if k == kp:
                    gram_ok &= canon(acc) == canon(mono(0, 150 * (u == v) - 30))
                else:
                    cross_ok &= canon(acc) == (0,) * 5
check(gram_ok, "Gram <F_{u,k}, F_{v,k}> = 150 delta_uv - 30 for every k (exact; Schur: 120/4 . 5 . (delta - 1/5)): "
      "rank 4 per k, the same Gram matrix for all four k")
check(cross_ok, "<F_{u,k}, F_{v,k'}> = 0 for k != k' (different R_z weights)")
print("        => span{F_{u,k}} = E15 (16 = 16), and V_n^15 = span{F_{u,k(n)} : u} for n = +-2, +-4; no 15 part on n = 0")
check(all(EF[u, k][M[INV[h]][q]] == EF[PI[h][u], k][q] for h in range(N) for u in range(5) for k in KS
          for q in range(N)),
      "lam_h F_{u,k} = F_{pi_h(u),k} for all 120 h: left translation permutes u the same way for every k, so "
      "J_{k'k}: F_{u,k} -> F_{u,k'} is an A5-equivariant isometry V_n^15 -> V_n'^15 (well defined: equal Gram matrices)")

# ------------------------------------------------------------------------------------ D. the block identity, all g
print("D  every right translation: 5 R_g F_{u,k} = sum_k' S_{k'k}(g) F_{u,k'},  S_{k'k}(g) = sum_j omega^{k' pi_g(j) - k j}")


def S_of(g):
    return {(kp, k): tuple(sum(1 for j in range(5) if (kp * PI[g][j] - k * j) % 5 == a) for a in range(5))
            for kp in KS for k in KS}


SG = [S_of(g) for g in range(N)]
blk_ok = True
for g in range(N):
    S = SG[g]
    for k in KS:
        for u in range(5):
            Fk = EF[u, k]
            for q in range(N):
                rhs = zw_add(*[zw_rot(S[kp, k], EF[u, kp][q]) for kp in KS])
                blk_ok &= canon(rhs) == canon(mono(Fk[M[q][g]], 5))
check(blk_ok, "vector identity 5 R_g F_{u,k} = sum_k' S_{k'k}(g) F_{u,k'} on C(2I) for all 120 g, 20 (u,k), 120 q "
      "(288000 exact identities in Z[omega])")
print("        => P_n' R_g P_n = (S_{k'k}(g)/5) J_{k'k} on V_n^15 and its Gram is lambda_g(n -> n')/25 with "
      "lambda_g = |S_{k'k}(g)|^2")
LAM = []                                   # LAM[g][(n, n')] = lambda_g(n -> n') as (a, b) = a + b phi
NS = (2, 4, -4, -2)
for g in range(N):
    LAM.append({(n, n2): to_phi(zw_mul(SG[g][KOFN[n2 % 10], KOFN[n % 10]], zw_conj(SG[g][KOFN[n2 % 10], KOFN[n % 10]])))
                for n in NS for n2 in NS})
check(all(sum(LAM[g][n, n2][0] for n2 in NS) == 25 and sum(LAM[g][n, n2][1] for n2 in NS) == 0
          and sum(LAM[g][n2, n][0] for n2 in NS) == 25 and sum(LAM[g][n2, n][1] for n2 in NS) == 0
          for g in range(N) for n in NS),
      "unitarity: for every g every row and every column of lambda_g sums to exactly 25")
check(all(LAM[g][n, n2] == LAM[g][-n, -n2] for g in range(N) for n in NS for n2 in NS),
      "reality of the irrep 4: lambda_g(-n -> -n') = lambda_g(n -> n') for every g")

# --------------------------------------------------------------------------------------- E. double-coset classification
print("E  classification: lambda_g depends only on the double coset <z> g <z>")
DC, dc_of = [], {}
for g in range(N):
    if g in dc_of:
        continue
    cos = sorted({M[M[a][g]][b] for a in ZPOW for b in ZPOW})
    for x in cos:
        dc_of[x] = len(DC)
    DC.append(cos)
sizes = sorted(len(c) for c in DC)
check(sizes == [10, 10, 50, 50], f"<z>\\2I/<z> has exactly four double cosets, sizes {sizes}")
check(all(LAM[g] == LAM[c[0]] for c in DC for g in c), "lambda_g is constant on every double coset")


def table(g):
    return tuple(tuple(LAM[g][n, n2] for n2 in NS) for n in NS)


TAB = {i: table(c[0]) for i, c in enumerate(DC)}
fib = dc_of[z]
check(set(DC[fib]) == ZPOW, "the fibre <z> is one double coset (10 elements)")
I25 = tuple(tuple((Fraction(25 if n == n2 else 0), Fraction(0)) for n2 in NS) for n in NS)
C25 = tuple(tuple((Fraction(25 if n2 == -n else 0), Fraction(0)) for n2 in NS) for n in NS)
check(TAB[fib] == I25, "on <z>: lambda = 25 delta(n' = n) (charge preserved)")
NORM = [g for g in range(N) if sorted(M[M[g][x]][INV[g]] for x in ZPOW) == sorted(ZPOW)]
dih = [i for i in range(4) if i != fib and set(DC[i]) <= set(NORM)]
check(len(NORM) == 20 and len(dih) == 1 and sorted(NORM) == sorted(DC[fib] + DC[dih[0]])
      and all(M[M[r][z]][INV[r]] == INV[z] for r in DC[dih[0]]),
      "the normaliser of <z> has 20 elements = <z> + one double coset of 10, each inverting z (the dihedral coset)")
check(TAB[dih[0]] == C25, "on the dihedral coset: lambda = 25 delta(n' = -n) (charge conjugation)")
gen = [i for i in range(4) if i not in (fib, dih[0])]
EDGES = [c for c in CPHI if c not in ZPOW]
ecos = sorted({dc_of[c] for c in EDGES})
check(len(EDGES) == 10 and len(ecos) == 1 and ecos[0] in gen,
      "all 10 non-fibre 600-cell edges at 1 lie in ONE generic double coset (call it G_e; the other is G_o)")
Ge, Go = ecos[0], [i for i in gen if i != ecos[0]][0]
r0 = DC[dih[0]][0]
check(all(LAM[M[r0][g]][n, n2] == LAM[g][n, -n2] for g in range(N) for n in NS for n2 in NS),
      "left multiplication by a dihedral element flips the target charge: lambda_{r g}(n -> n') = lambda_g(n -> -n')")
check(all(dc_of[M[r0][g]] == Go for g in DC[Ge]), "so G_o = r G_e and the table of G_o is that of G_e with n' -> -n'")
FIVE, SM, SP = (Fraction(5), Fraction(0)), (Fraction(10), Fraction(-5)), (Fraction(5), Fraction(5))   # 5, 5/phi^2, 5 phi^2
Y1TAB = {}
for n in NS:
    for n2 in NS:
        Y1TAB[n, n2] = FIVE if abs(n2) == abs(n) else (SM if n * n2 > 0 else SP)
check(all(LAM[c][n, n2] == Y1TAB[n, n2] for c in EDGES for n in NS for n2 in NS),
      "for every one of the 10 non-fibre edges lambda is EXACTLY the Y_1 LEMMA's table: 5 (n' = +-n), 5/phi^2 = 10 - 5phi "
      "(same sign), 5 phi^2 = 5 + 5phi (opposite sign); in particular Y_1^dag Y_1 = 25|D_{4<-2}(s)|^2 = 5/phi^2")
check(all(LAM[g][n, n2] == Y1TAB[n, n2] for g in DC[Ge] for n in NS for n2 in NS)
      and all(LAM[g][n, n2] == Y1TAB[n, -n2] for g in DC[Go] for n in NS for n2 in NS),
      "G_e (50 icosians) carries the Y_1 table, G_o (50) its mirror (5/phi^2 <-> 5 phi^2); four tables in all")
check(all(TAB[Ge][i][j] == TAB[Ge][j][i] for i in range(4) for j in range(4)) and
      all(dc_of[INV[g]] == dc_of[g] for g in range(N)),
      "every double coset is closed under inversion, so every table is symmetric (lambda_{g^-1} = lambda_g^T)")
print("        the four tables (rows n = +2, +4, -4, -2; columns n'):")
for nm, i in (("<z>", fib), ("dihedral", dih[0]), ("G_e (edges)", Ge), ("G_o", Go)):
    print(f"        {nm:12s} size {len(DC[i]):2d}: " + " | ".join(" ".join(f"{phistr(x):>9s}" for x in row) for row in TAB[i]))

# --------------------------------------------------------------------------------------------- F. the closed form
print("F  closed form at one edge: lambda_s(n -> n') = |sum_{j in Z5} omega^{k' pi_s(j) - k j}|^2")
s0 = min(EDGES)
print(f"        base edge s = archived index {s0}; pi_s = {PI[s0]} on the Q8 labels j = 0..4 (a_j = z^j a_0 z^-j)")
mult_ok = True
for n in NS:
    for n2 in NS:
        k, kp = KOFN[n % 10], KOFN[n2 % 10]
        ex = sorted((kp * PI[s0][j] - k * j) % 5 for j in range(5))
        val = to_phi(zw_mul(SG[s0][kp, k], zw_conj(SG[s0][kp, k])))
        mult_ok &= val == Y1TAB[n, n2]
        print(f"        n={n:+d} -> n'={n2:+d}: (k,k')=({k},{kp}) exponents {ex}  |S|^2 = {phistr(val)}")
check(mult_ok, "the 16 exponential sums at the base edge reproduce the table")


def shape(ex):
    """(centre c, d, kind) if the multiset is {c, c+-d, c+-d} ('122') or {c, c, c, c+-d} ('311'), else None"""
    for c in range(5):
        for d in (1, 2):
            if sorted(ex) == sorted([c, (c + d) % 5, (c - d) % 5, (c + d) % 5, (c - d) % 5]):
                return (c, d, "122")
            if sorted(ex) == sorted([c, c, c, (c + d) % 5, (c - d) % 5]):
                return (c, d, "311")
    return None


shp_ok = True
for n in NS:
    for n2 in NS:
        k, kp = KOFN[n % 10], KOFN[n2 % 10]
        sh = shape([(kp * PI[s0][j] - k * j) % 5 for j in range(5)])
        want = "122" if abs(n2) == abs(n) else "311"
        want_d = None if want == "122" else (2 if n * n2 > 0 else 1)     # 3 + 2cos(4pi/5) = 3 - phi; 3 + 2cos(2pi/5) = 2 + phi
        shp_ok &= sh is not None and sh[2] == want and (want_d is None or sh[1] == want_d)
check(shp_ok, "at the base edge every exponent multiset is symmetric about a centre c: shape {c, c+-d, c+-d} (sum "
      "omega^c(1 + 4cos(2 pi d/5)) = +-sqrt5 omega^c) exactly when n' = +-n, shape {c,c,c,c+-d} otherwise, with d = 2 "
      "(sum omega^c(3 - phi), same sign) or d = 1 (sum omega^c(2 + phi), opposite sign)")
fixed = [j for j in range(5) if PI[s0][j] == j]
check(chi4[s0] == len(fixed) - 1 == -1, "pi_s is a 5-cycle (chi_4(s) = -1), not a power of pi_z (s is off the fibre)")
# every matrix coefficient, every g: S_{k'k}(g) = omega^c r with r real in {0, 5, +sqrt5, -sqrt5, sqrt5 phi, sqrt5/phi}
REALS = {"0": (0, 0, 0, 0, 0), "5": (5, 0, 0, 0, 0), "+sqrt5": (1, 2, 0, 0, 2), "-sqrt5": (1, 0, 2, 2, 0),
         "sqrt5*phi": (3, 1, 0, 0, 1), "sqrt5/phi": (3, 0, 1, 1, 0)}
check(to_phi(REALS["+sqrt5"]) == (-1, 2) and to_phi(REALS["-sqrt5"]) == (1, -2) and to_phi(REALS["sqrt5*phi"]) == (2, 1)
      and to_phi(REALS["sqrt5/phi"]) == (3, -1),
      "Z[omega] forms: sqrt5 = 2phi - 1 = 1 + 2(omega + omega^4), sqrt5 phi = 2 + phi, sqrt5/phi = 3 - phi")
RC = {nm: canon(v) for nm, v in REALS.items()}
kinds = {}
amp_ok = True
for g in range(N):
    for kk, Sv in SG[g].items():
        hit = [(nm, c) for c in range(5) for nm, rc in RC.items() if canon(zw_rot(Sv, -c)) == rc]
        amp_ok &= len({nm for nm, _ in hit}) == 1
        if hit:
            kinds.setdefault(dc_of[g], set()).add(hit[0][0])
check(amp_ok, "for ALL 120 g and all 16 (k,k'): S_{k'k}(g) = omega^c . r with r in {0, 5, +-sqrt5, sqrt5 phi, sqrt5/phi} "
      "(unique r): every Hopf-weight matrix element of the irrep 4 is mu_10 x {0, 1, 1/sqrt5, phi/sqrt5, 1/(phi sqrt5)}")
check(kinds[fib] == {"0", "5"} and kinds[dih[0]] == {"0", "5"}
      and kinds[Ge] == kinds[Go] == {"+sqrt5", "-sqrt5", "sqrt5*phi", "sqrt5/phi"},
      "the normaliser cosets use only {0, 5}; both generic cosets use exactly {+-sqrt5, sqrt5 phi, sqrt5/phi}: "
      "|D| = 1/sqrt5 (n' = +-n), 1/(phi sqrt5) and phi/sqrt5 (the two modulus-changing channels)")

print(f"\n{NCHK} checks, {len(FAILS)} failures, {time.time() - T0:.1f} s")
if FAILS:
    print("FAILED:")
    for f in FAILS:
        print("  " + f)
    sys.exit(1)
print("PASS (executed): Peter-Weyl form of every right-translation block on the Q55 15 sector; four double-coset tables;"
      " the Y_1 table is the G_e table of the A5 irrep 4")
