#!/usr/bin/env python3
r"""Q167 [derive] (Gate E): does the level-resolved hidden readout of the Q124a heat bath obey
a second law?

Objects (all original; nothing new declared). The Q166 certificate is executed unmodified
first (it executes Q165 unmodified), and every object is taken from those namespaces: the
Q124a bath (444 states, 1032 one-spin links, heat-bath rates 1/(1+exp(beta dH)), dt = 1/13),
the Q101 face source h = P (C Pl s)^2, sigma_x = hhat hhat^T (h != 0), the five exact orbits
and the exact 5 x 5 link-count matrix N.

Readout (as stated in the Q166 "Next"):
    Gt(pi) = (+)_l  sum_{H(x) = l} pi(x) sigma_x          (three energy levels l = 0, 1, 2)
For the 24 states with h = 0 the readout is an isotropic (1 - p0) P3/4 + p0 P5/4; the declared
P/8 is p0 = 1/2. Dt_n = D(Gt pi_n || Gt pi_beta).

What this certificate proves (see Q167_LEVEL_RESOLVED_SECOND_LAW.md):
  [1] exact reduction: on orbit-invariant starts w (5-vector of orbit weights),
      Dt = KL(L w || L pi_beta) for the 5 x 5 column-stochastic matrix
          L = [[1,0,0,0,0],[0,1,1-p,0,0],[0,0,p,0,0],[0,0,0,1-p0,3/4],[0,0,0,p0,1/4]],
      p = p5(E1a) = 490/739 + 105 sqrt5/1478, det L = p (1 - 4 p0)/4, invertible iff p0 != 1/4
      (float cross-check against the 20 x 20 block readout on the 444 chain).
  [2] exact: no-dilation / dilation dichotomy. The lumped chain is T = I + dt(d K_dn + u K_up)
      with integer generators and d + u = 1, d, u > 0 for every real beta. A stochastic map
      T' on the readout with T' L = L T exists (for some dt > 0, equivalently for every
      beta) iff p0 = 1. For p0 in [0, 1) \ {1/4} some off-diagonal entry of
      L K_dn L^-1 is negative while the matching entry of L K_up L^-1 is 0, so T' = L T L^-1
      (the only candidate) is not stochastic for any beta, dt > 0. For p0 = 1/2:
      T'[(1,3),(2,3)] = dt d (3 - 4p) < 0 exactly.
  [3] THEOREM (p0 = 1, exact): every off-diagonal of L K_dn L^-1, L K_up L^-1 is >= 0 and
      every diagonal is >= -13, so T' is stochastic for dt <= 1/13 and every beta in R.
      By data processing Dt_n is non-increasing for every invariant start, every beta.
  [4] OBSTRUCTION (p0 = 1/2, rigorous interval arithmetic incl. logs): at beta = -1,
      w0 = (1, 9, 3, 27, 0)/40, Dt_1 > Dt_0.
  [5] scope (float): p0 = 1/2 invariant starts, beta >= -1/2: no one-step rise above
      1e-14 in 20000 Dirichlet starts per beta; local contraction ratio < 1.
  [6] OBSTRUCTION (general starts, exact, every beta in R, every dt > 0, every p0): there are
      states i != j at the same level with sigma_i = sigma_j exactly (h_i = +-h_j), j not the
      flip of i, whose neighbour sums S_i(l') = sum_{k ~ i, H(k) = l'} sigma_k differ at a level
      l' != H(i). So y = pi_beta + eps (e_i - e_j) has Gt y = Gt pi_beta (Dt_0 = 0) but
      Gt(M y) != Gt pi_beta (Dt_1 > 0). The kernel of Gt is not bath-invariant.

Exit code non-zero on any failure.
"""
import contextlib
import io
import math
import runpy
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
Q166 = HERE.parent / "2026-12-01_q166_hidden_second_law" / "Q166_HIDDEN_SECOND_LAW.py"
with contextlib.redirect_stdout(io.StringIO()):
    h6 = runpy.run_path(str(Q166), run_name="q166_import")       # raises on any Q166/Q165 failure
g = h6["g"]                                                    # Q165 namespace
print("[0] Q166 certificate (which executes Q165) executed unmodified; all assertions passed; "
      "objects reused")

Q5, ZERO = g["Q5"], g["ZERO"]
NS, links, states = g["NS"], g["links"], g["states"]
h3s, h5s, n3s, n5s = g["h3s"], g["h5s"], g["n3s"], g["n5s"]
P5ex, P3ex = g["P5"], g["P3"]
bath, gibbs = g["bath"], g["gibbs"]
N, LEV, size, cid, flip = h6["N"], h6["LEV"], h6["size"], h6["cid"], h6["flip"]
P5VAL, p5a, sig = h6["P5VAL"], h6["p5a"], h6["sig"]
Iv, S5, exp_iv, q5iv = h6["Iv"], h6["S5"], h6["exp_iv"], h6["q5iv"]
NAMES = h6["NAMES"]
ONE = Q5(1)
F20 = range(20)
assert N == [[0, 4, 2, 0, 0], [2, 0, 0, 1, 2], [1, 0, 0, 0, 2], [0, 5, 0, 1, 0], [0, 2, 2, 0, 1]]
assert LEV == [0, 1, 1, 2, 2] and NAMES == ["ground", "E1b", "E1a", "h0", "barrier"]
p = p5a
assert P5VAL[0] == Q5(Fr(1, 4)) and P5VAL[1] == ZERO and P5VAL[4] == Q5(Fr(1, 4))


def Lmat(p0):
    p0 = Q5(p0) if not isinstance(p0, Q5) else p0
    q = Q5(Fr(1, 4))
    return [[ONE, ZERO, ZERO, ZERO, ZERO],
            [ZERO, ONE, ONE - p, ZERO, ZERO],
            [ZERO, ZERO, p, ZERO, ZERO],
            [ZERO, ZERO, ZERO, ONE - p0, ONE - q],
            [ZERO, ZERO, ZERO, p0, q]]


ROWS = ["(0)", "(1,3)", "(1,5)", "(2,3)", "(2,5)"]

# ----------------------------------------------------------------------------
# 1. Exact reduction to a 5-outcome classical divergence (float cross-check on 444 chain)
# ----------------------------------------------------------------------------
# Level-l block of Gt(w) for an invariant w: sum_c w_c sigmabar_c with
# sigmabar_c = (1 - p5_c) P3/4 + p5_c P5/4 (Q165 B / Q166 [3], exact). Level 0 has one orbit,
# so its block is g * (3P3 + P5)/16; the 4-fold degeneracy cancels in the relative entropy.
LEVf = np.array([LEV[c] for c in cid])
P3f, P5f = h6["P3f"], h6["P5f"]
pf = float(p)


def Lf(p0):
    return np.array([[1, 0, 0, 0, 0], [0, 1, 1 - pf, 0, 0], [0, 0, pf, 0, 0],
                     [0, 0, 0, 1 - p0, .75], [0, 0, 0, p0, .25]])


def kl(x, q):
    m = x > 0
    return float((x[m] * np.log(x[m] / q[m])).sum())


def sig_p0(p0):
    s = sig.copy()
    for i in range(NS):
        if P5VAL[cid[i]] is None:
            s[i] = (1 - p0) * P3f / 4 + p0 * P5f / 4
    return s


def Dt_full(x, xb, S):
    t = 0.0
    for l in range(3):
        r = np.tensordot(x[LEVf == l], S[LEVf == l], 1)
        s = np.tensordot(xb[LEVf == l], S[LEVf == l], 1)
        se, sU = np.linalg.eigh(s)
        k = se > 1e-12
        w = np.linalg.eigvalsh(r)
        w = w[w > 1e-13]
        t += float((w * np.log(w)).sum() - np.trace(r @ (sU[:, k] * np.log(se[k])) @ sU[:, k].T))
    return t


Cm = np.zeros((5, NS))
for x in range(NS):
    Cm[cid[x], x] = 1
rng = np.random.default_rng(167)
for p0 in (0.5, 1.0):
    S = sig_p0(p0)
    for beta in (3.0, -1.0):
        pb = gibbs(beta)
        for _ in range(3):
            w = rng.dirichlet(np.ones(5))
            x = (Cm.T @ (w / np.array(size, float)))
            assert abs(x.sum() - 1) < 1e-12
            a = Dt_full(x, pb, S)
            b = kl(Lf(p0) @ w, Lf(p0) @ (Cm @ pb))
            assert abs(a - b) < 1e-11, (a, b)
detL = (Q5(Fr(1, 4)) - 4 * Q5(Fr(1, 2)) * Q5(Fr(1, 4))) * p   # det L at p0 = 1/2 = p (1-4p0)/4
assert detL == p * (ONE - 4 * Q5(Fr(1, 2))) * Q5(Fr(1, 4)) and detL != ZERO
print("[1] exact reduction: on orbit-invariant starts Dt = KL(L w || L pi_beta), L 5x5 "
      "column-stochastic over Q(sqrt5) with det L = p(1 - 4p0)/4, p = p5(E1a) = 490/739 + "
      "105 sqrt5/1478 (float cross-check vs the 20x20 level blocks on the 444 chain < 1e-11, "
      "p0 = 1/2 and 1, beta = 3 and -1)")

# ----------------------------------------------------------------------------
# 2-3. Exact dilation dichotomy
# ----------------------------------------------------------------------------
def gen(kind):
    K = [[ZERO] * 5 for _ in range(5)]
    for c in range(5):
        for c2 in range(5):
            if c2 != c and N[c][c2] and ((LEV[c2] < LEV[c]) if kind == "dn" else (LEV[c2] > LEV[c])):
                K[c2][c] = K[c2][c] + N[c][c2]
                K[c][c] = K[c][c] - N[c][c2]
    return K


Kdn, Kup = gen("dn"), gen("up")
# no same-level inter-orbit links: T = I + dt (d Kdn + u Kup), d = 1/(1+e^{-beta g1}),
# u = 1/(1+e^{beta g1}), d + u = 1, both > 0 for every real beta.
for c in range(5):
    for c2 in range(5):
        if c != c2 and N[c][c2]:
            assert LEV[c] != LEV[c2]


def mm(A, B):
    return [[sum((A[i][k] * B[k][j] for k in range(5)), ZERO) for j in range(5)] for i in range(5)]


def minv(A):
    n = 5
    M = [list(r) + [ONE if i == j else ZERO for j in range(n)] for i, r in enumerate(A)]
    for c in range(n):
        piv = next(r for r in range(c, n) if M[r][c] != ZERO)
        M[c], M[piv] = M[piv], M[c]
        iv = ONE / M[c][c]
        M[c] = [z * iv for z in M[c]]
        for r in range(n):
            if r != c and M[r][c] != ZERO:
                f = M[r][c]
                M[r] = [a - f * b for a, b in zip(M[r], M[c])]
    return [r[n:] for r in M]


def readout_gens(p0):
    L = Lmat(p0)
    Li = minv(L)
    assert mm(L, Li) == [[ONE if i == j else ZERO for j in range(5)] for i in range(5)]
    return mm(mm(L, Kdn), Li), mm(mm(L, Kup), Li)


def offdiag_min(A):
    return min((A[i][j] for i in range(5) for j in range(5) if i != j), key=lambda z: float(z))


# p0 = 1/2 (declared P/8): negative off-diagonals, exact
Adn, Aup = readout_gens(Fr(1, 2))
assert Adn[1][3] == 3 - 4 * p and Aup[1][3] == ZERO and Adn[1][3] < 0
assert Adn[2][4] < 0 and Aup[2][4] == ZERO
print("[2] exact, p0 = 1/2: T' = L T L^-1 has T'[(1,3),(2,3)] = dt d (3 - 4p) = dt d (257 - "
      "210 sqrt5)/739 < 0 and T'[(1,5),(2,5)] < 0 for EVERY beta and dt > 0 (the matching "
      "up-generator entries are exactly 0). L is invertible, so T' is the only map on the "
      "readout that acts as the bath: no stochastic dilation, data processing is unavailable")
# closed forms of the level-2 columns, checked exactly on a grid of rational p0
for p0 in (Fr(0), Fr(1, 8), Fr(3, 8), Fr(1, 2), Fr(5, 8), Fr(3, 4), Fr(9, 10), Fr(99, 100), Fr(1)):
    Adn, Aup = readout_gens(p0)
    P0 = Q5(p0)
    den = ONE - 4 * P0
    assert Adn[1][3] == (5 - 4 * P0 * (4 - 2 * p)) / den
    assert Adn[2][3] == -8 * p * P0 / den
    assert Adn[4][3] == -P0 / den
    assert Adn[1][4] == (4 * (ONE - P0) * (4 - 2 * p) - 15) / den
    assert Adn[2][4] == 8 * p * (ONE - P0) / den
    assert Adn[3][4] == 3 * (ONE - P0) / den
    assert all(Aup[i][j] == ZERO for i in range(5) for j in (3, 4))
    if p0 != 1:
        assert offdiag_min(Adn) < 0
assert 4 * (4 - 2 * p) - 15 < 0 and p > 0   # p0 < 1/4: entry (1,3) of column (2,5) < 0
print("[2] exact closed forms of the level-2 columns (den = 1 - 4p0), verified on 9 rational p0: "
      "(1,3)|(2,3) = (5 - 4p0(4 - 2p))/den, (1,5)|(2,3) = -8p p0/den, (2,5)|(2,3) = -p0/den, "
      "(1,3)|(2,5) = (4(1-p0)(4-2p) - 15)/den, (1,5)|(2,5) = 8p(1-p0)/den, (2,3)|(2,5) = "
      "3(1-p0)/den; up-generator columns zero. p0 < 1/4: (1,3)|(2,5) < 0 since 16 - 8p < 15. "
      "1/4 < p0 < 1: (1,5)|(2,5) < 0. So a stochastic dilation exists only if p0 = 1")

# p0 = 1: dilation exists, exact
Adn, Aup = readout_gens(Fr(1))
for A in (Adn, Aup):
    assert all(A[i][j] >= 0 for i in range(5) for j in range(5) if i != j)
    assert all(sum((A[i][j] for i in range(5)), ZERO) == ZERO for j in range(5))
    assert all(-A[i][i] <= 13 for i in range(5))
diag_max = max(float(-A[i][i]) for A in (Adn, Aup) for i in range(5))
print(f"[3] THEOREM, exact, p0 = 1 (h = 0 read as P5/4): L Kdn L^-1 and L Kup L^-1 are generators "
      f"(off-diagonals >= 0, zero column sums), max diagonal magnitude {diag_max:.4f} <= 13. "
      "Since d + u = 1, T' = I + dt(d Adn + u Aup) is stochastic for every beta in R and "
      "dt <= 1/13 (the declared dt), T' L = L T and T' L pi_beta = L pi_beta. Data processing: "
      "Dt_(n+1) <= Dt_n for every invariant start, every beta")
# float sanity of [3]
L1 = Lf(1.0)
for beta in (-3.0, -1.0, 0.0, 3.0):
    T = h6["chain"](beta)
    q = L1 @ h6["gw"](beta)
    W = rng.dirichlet(np.ones(5) * 0.3, size=2000)
    for w in W:
        assert kl(L1 @ T @ w, q) <= kl(L1 @ w, q) + 1e-14
print("[3] float sanity: 8000 invariant Dirichlet starts, beta in {-3, -1, 0, 3}: no rise at p0 = 1")

# ----------------------------------------------------------------------------
# 4. Rigorous rise at p0 = 1/2, beta = -1 (interval arithmetic, logs included)
# ----------------------------------------------------------------------------
LN2_cache = []


def atanh_iv(t, nterms=110):        # t rational, 0 <= t <= 1/3
    assert 0 <= t <= Fr(1, 3)
    s = Iv(0)
    tt = Iv(t)
    t2 = Iv(t) * Iv(t)
    pw = tt
    for n in range(nterms):
        s = s + pw * Iv(Fr(1, 2 * n + 1))
        pw = pw * t2
    rem = pw.hi / ((2 * nterms + 1) * (1 - Fr(1, 9)))
    return Iv(s.lo, s.hi + rem)


def ln2():
    if not LN2_cache:
        LN2_cache.append(atanh_iv(Fr(1, 3)) * 2)
    return LN2_cache[0]


def ln_rat_lo_hi(x):                 # enclosure of ln x, x a positive Fraction
    assert x > 0
    k = 0
    while x >= 2:
        x /= 2; k += 1
    while x < 1:
        x *= 2; k -= 1
    t = (x - 1) / (x + 1)
    return atanh_iv(t) * 2 + ln2() * k


def ln_iv(v):
    a, b = ln_rat_lo_hi(v.lo), ln_rat_lo_hi(v.hi)
    return Iv(a.lo, b.hi)


_l2 = ln_iv(Iv(Fr(2)))
assert Fr(69314718055994530941, 10 ** 20) < _l2.lo <= _l2.hi < Fr(69314718055994530942, 10 ** 20)
_l3 = ln_iv(Iv(Fr(3)))
assert Fr(109861228866810969, 10 ** 17) < _l3.lo <= _l3.hi < Fr(109861228866810970, 10 ** 17)
E1 = exp_iv(S5 - 1)                     # e^{g1}, beta = -1: e^{beta g1} = 1/E1
Y = E1.inv()
up = (Y + 1).inv()                      # dH = +g1: 1/(1 + e^{beta g1})
dn = Y / (Y + 1)
rate = {1: up, -1: dn}
DT = Fr(1, 13)


def iv_chain():
    T = [[Iv(0) for _ in range(5)] for _ in range(5)]
    for c in range(5):
        out = Iv(0)
        for c2 in range(5):
            if c2 != c and N[c][c2]:
                T[c2][c] = Iv(DT * N[c][c2]) * rate[LEV[c2] - LEV[c]]
                out = out + T[c2][c]
        T[c][c] = 1 - out
        assert T[c][c].lo > 0
    return T


def iv_matvec(A, x):
    return [sum((A[i][j] * x[j] for j in range(5)), Iv(0)) for i in range(5)]


Tiv = iv_chain()
num = [Iv(size[c]) * (E1 * E1 if LEV[c] == 2 else (E1 if LEV[c] == 1 else Iv(1))) for c in range(5)]
Z = sum(num, Iv(0))
pib = [Iv(n.lo / Z.hi, n.hi / Z.lo) for n in num]
pv = q5iv(p)
Liv = [[Iv(1), Iv(0), Iv(0), Iv(0), Iv(0)],
       [Iv(0), Iv(1), 1 - pv, Iv(0), Iv(0)],
       [Iv(0), Iv(0), pv, Iv(0), Iv(0)],
       [Iv(0), Iv(0), Iv(0), Iv(Fr(1, 2)), Iv(Fr(3, 4))],
       [Iv(0), Iv(0), Iv(0), Iv(Fr(1, 2)), Iv(Fr(1, 4))]]
qv = iv_matvec(Liv, pib)


def kl_iv(z, q):
    t = Iv(0)
    for a, b in zip(z, q):
        if a.hi == 0:
            continue
        assert a.lo > 0 and b.lo > 0
        t = t + a * (ln_iv(a) - ln_iv(b))
    return t


w0 = [Iv(Fr(k, 40)) for k in (1, 9, 3, 27, 0)]
w1 = iv_matvec(Tiv, w0)
D0 = kl_iv(iv_matvec(Liv, w0), qv)
D1 = kl_iv(iv_matvec(Liv, w1), qv)
assert D1.lo > D0.hi, (float(D0.hi), float(D1.lo))
print(f"[4] RIGOROUS (outward-rounded intervals, sqrt5, e^g1 and all logs enclosed): p0 = 1/2, "
      f"beta = -1, w0 = (1, 9, 3, 27, 0)/40: Dt_0 in [{float(D0.lo):.9f}, {float(D0.hi):.9f}], "
      f"Dt_1 in [{float(D1.lo):.9f}, {float(D1.hi):.9f}]: Dt_1 > Dt_0. The declared P/8 "
      "level-resolved readout has no second law on invariant starts at negative temperature")

# ----------------------------------------------------------------------------
# 5. Scope (float) for p0 = 1/2
# ----------------------------------------------------------------------------
L2 = Lf(0.5)
scope = {}
for beta in (-3.0, -1.0, -0.5, 0.0, 0.5, 1.0, 2.0, 3.0, 8.0):
    T = h6["chain"](beta)
    q = L2 @ h6["gw"](beta)
    W = np.vstack([rng.dirichlet(np.ones(5) * a, size=5000) for a in (0.1, 0.5, 1.0, 5.0)])
    Z0 = W @ L2.T
    Z1 = W @ (L2 @ T).T
    with np.errstate(divide="ignore", invalid="ignore"):
        f0 = np.where(Z0 > 0, Z0 * np.log(Z0 / q), 0).sum(1)
        f1 = np.where(Z1 > 0, Z1 * np.log(Z1 / q), 0).sum(1)
    rise = float((f1 - f0).max())
    G = L2.T @ np.diag(1 / q) @ L2
    B = np.linalg.qr(np.vstack([np.ones(5), np.eye(5)]).T)[0][:, 1:5]
    lr = float(max(np.linalg.eigvals(np.linalg.solve(B.T @ G @ B, B.T @ T.T @ G @ T @ B)).real))
    scope[beta] = (rise, lr)
    if beta >= -0.5:
        assert rise < 1e-14 and lr < 1
print("[5] scope (float), p0 = 1/2, 20000 invariant Dirichlet starts per beta: "
      "beta: max one-step rise / local chi^2 contraction ratio")
for beta, (r_, l_) in scope.items():
    print(f"      beta = {beta:5.1f}: {r_: .3e} / {l_:.6f}")
print("    no rise above 1e-14 for beta >= -1/2 (sampling evidence only, not a proof)")

# ----------------------------------------------------------------------------
# 6. General starts: the kernel of Gt is not bath-invariant (exact, every beta, dt, p0)
# ----------------------------------------------------------------------------
hv = [[a + b for a, b in zip(h3s[i], h5s[i])] for i in range(NS)]
nrm = [n3s[i] + n5s[i] for i in range(NS)]
nbr = [[] for _ in range(NS)]
for i, j, k in links:
    nbr[i].append(j); nbr[j].append(i)
hdf = h6["g"]["hd"]


def sig_ex(k):
    return [[hv[k][a] * hv[k][b] / nrm[k] for b in F20] for a in F20]


def same_sigma_exact(i, j):
    return all(x == y for x, y in zip(hv[i], hv[j])) or all(x == -y for x, y in zip(hv[i], hv[j]))


def nsum(i, lev):                        # exact sum of sigma_k over neighbours k of i at level lev,
    acc = [[ZERO] * 20 for _ in F20]     # h = 0 neighbours counted separately (p0-isotropic)
    n0 = 0
    for k in nbr[i]:
        if LEV[cid[k]] != lev:
            continue
        if nrm[k] == ZERO:
            n0 += 1; continue
        s = sig_ex(k)
        acc = [[acc[a][b] + s[a][b] for b in F20] for a in F20]
    return acc, n0


found = None
pairs_by_orbit = {}
for i in range(NS):
    if nrm[i] == ZERO:
        continue
    for j in range(i + 1, NS):
        if j == flip[i] or cid[j] != cid[i] or nrm[j] == ZERO:
            continue
        if min(np.abs(hdf[i] - hdf[j]).max(), np.abs(hdf[i] + hdf[j]).max()) > 1e-9:
            continue
        pairs_by_orbit[NAMES[cid[i]]] = pairs_by_orbit.get(NAMES[cid[i]], 0) + 1
        if found is None and NAMES[cid[i]] == "E1b":
            found = (i, j)
i, j = found
assert same_sigma_exact(i, j) and j != flip[i] and LEV[cid[i]] == LEV[cid[j]] == 1
diff_levels = []
for lev in (0, 2):
    Si, ni = nsum(i, lev)
    Sj, nj = nsum(j, lev)
    assert ni == nj                       # equal h = 0 neighbour counts: p0 drops out
    if Si != Sj:
        diff_levels.append(lev)
assert diff_levels, "no differing neighbour sum"
print(f"[6] exact: states i = {i}, j = {j} (both E1b, j != flip(i)) have h_i = +-h_j in Q(sqrt5), "
      f"so sigma_i = sigma_j; their exact neighbour sums S(l') differ at level(s) {diff_levels} "
      "(equal numbers of h = 0 neighbours, so p0 drops out). Non-flip same-sigma pairs per orbit: "
      f"{pairs_by_orbit}")
print("    Hence for EVERY beta in R, every dt for which M is stochastic, p0 in [0, 1] and 0 < eps <= pi_beta(j): "
      "y = pi_beta + eps(e_i - e_j) has Gt(y) = Gt(pi_beta), Dt_0 = 0, while block l' of "
      "Gt(M y) - Gt(pi_beta) = eps dt r_beta(1 -> l') (S_i(l') - S_j(l')) != 0, so Dt_1 > 0")
# float illustration at the declared beta = 3, p0 = 1/2
S = sig_p0(0.5)
M3, _ = bath(3.0)
pb = gibbs(3.0)
eps = pb[j]
y = pb.copy(); y[i] += eps; y[j] -= eps
d0, d1 = Dt_full(y, pb, S), Dt_full(M3 @ y, pb, S)
assert abs(d0) < 1e-13 and d1 > 1e-9
print(f"    float illustration, beta = 3, p0 = 1/2, eps = pi_3(j) = {eps:.3e}: Dt_0 = {d0:.1e}, "
      f"Dt_1 = {d1:.3e}")
print("ALL CHECKS PASSED: Q167 invariant starts: the level-resolved readout admits a bath dilation "
      "exactly when h = 0 reads P5/4 (p0 = 1), and then obeys a second law for every beta; for the "
      "declared P/8 no dilation exists and the second law fails rigorously at beta = -1 (beta >= 0 "
      "open, no rise found). General starts: it fails for every beta, dt and p0 (the readout "
      "kernel is not bath-invariant)")
