#!/usr/bin/env python3
"""Q166 [derive] (Gate E): is there a hidden second law for the native readout Gamma
of the Q124a heat bath?

Objects (all original; nothing new declared). The Q165 certificate
(2026-12-01_q165_heatbath_hidden_pushforward) is executed unmodified first, and every
object below is taken from its namespace: the Q101 face source h = P (C Pl s)^2, the
Q124a bath (444 states, 1032 one-spin links, heat-bath rates 1/(1+exp(beta dH)),
dt = 1/13), and the five exact source classes.

Readout (as stated in the Q165 "Next"): Gamma(pi) = sum_x pi(x) sigma_x, with
sigma_x = hhat_x hhat_x^T for h_x != 0 and sigma_x = P/8 for h_x = 0. This is a
classical-to-quantum preparation channel, so it is CPTP.

What this certificate proves (see Q166_HIDDEN_SECOND_LAW.md):
  [1] exact: the global flip (s, c) -> (-s, -c) is a bijection of the 444 states that
      preserves H, maps links to links and fixes the face source f. So M(beta, dt)
      commutes with the flip for every beta, dt, and Gamma o flip = Gamma: Gamma
      annihilates every flip-odd bath vector, including the Q123 persistence mode.
  [2] beta = 3 spectrum (float): the persistence mode 0.999919566 and the triplet
      0.999272191 are odd and Gamma-invisible; the first visible mode is the even
      triplet 0.999212391.
  [3] exact: the five source classes are exactly the orbits of Aut(icosahedron) (120
      graph automorphisms) x <flip>. The bath is strongly lumpable onto them (exact
      5 x 5 link-count matrix N). For every invariant start, Gamma(pi_n) = a P3 + b P5,
      and the hidden relative entropy is the binary KL divergence kl(p5_n || p5_beta).
  [4] data processing D(Gamma pi_n || Gamma pi_beta) <= D(pi_n || pi_beta), the right
      side non-increasing (float check along every trajectory below).
  [5] OBSTRUCTION, rigorous (interval arithmetic in Fractions, no floats): the hidden
      relative entropy is NOT monotone.
        (a) cooling quench: start uniform on the 444 states (beta' = 0), bath beta = 3:
            kl(p5_n || p5_3) strictly increases for n = 0, 1, 2, 3 (declared P/8 readout);
            the n = 0 -> 1 rise holds for every h = 0 readout weight p0 in [0, 1/2].
        (b) barrier orbit (120 states, H = -10, h != 0), bath beta = 3: strict rise
            from n = 2 to n = 3 for EVERY choice p0 in [0, 1] of the h = 0 readout's
            4_5 weight (the rise does not depend on the P/8 convention).
        (c) the same barrier start at beta = 0 (exact Q(sqrt5) data): strict rise
            from n = 10 to n = 11.
  [6] scope tables (float): point starts on each orbit over a beta grid; quench grid.
Exit code non-zero on any failure.
"""
import contextlib
import io
import math
import runpy
import sys
from fractions import Fraction as Fr
from math import isqrt
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
Q165 = HERE.parent / "2026-12-01_q165_heatbath_hidden_pushforward" / "Q165_HEATBATH_HIDDEN_PUSHFORWARD.py"
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(str(Q165), run_name="q165_import")      # raises on any Q165 failure
print("[0] Q165 certificate executed unmodified (all its assertions passed); objects reused")

NS, states, links, masks, index = g["NS"], g["states"], g["links"], g["masks"], g["index"]
fsrc, classes, moments = g["fsrc"], g["classes"], g["moments"]
hd, nz, Pf, P3f, P5f = g["hd"], g["nz"], g["Pf"], g["P3f"], g["P5f"]
bath, gibbs = g["bath"], g["gibbs"]
Q5, ZERO = g["Q5"], g["ZERO"]
Hmin, g1 = g["Hmin"], g["g1"]
p5a = g["p5a"]

# ----------------------------------------------------------------------------
# 1. Exact flip symmetry
# ----------------------------------------------------------------------------
FULL = (1 << 13) - 1
flip = [index.get(m ^ FULL, -1) for m in masks]
assert min(flip) >= 0 and sorted(flip) == list(range(NS))
assert all(flip[flip[i]] == i and flip[i] != i for i in range(NS))
assert all(states[flip[i]][3] == states[i][3] for i in range(NS))                  # H exact
linkset = {(min(i, j), max(i, j), k) for i, j, k in links}
assert all((min(flip[i], flip[j]), max(flip[i], flip[j]), k) in linkset for i, j, k in links)
assert all(fsrc[flip[i]] == fsrc[i] for i in range(NS))                           # f exact
print("[1] exact: the global flip is a fixed-point-free involution of the 444 states; it "
      "preserves H (in Q(sqrt5)), maps each spin-k link to a spin-k link and fixes the face "
      "source f = (C Pl s)^2. Hence M(beta, dt) F = F M(beta, dt) for all beta, dt, and "
      "Gamma o F = Gamma: Gamma kills every flip-odd vector")

# ----------------------------------------------------------------------------
# 2. beta = 3 spectrum by parity and visibility
# ----------------------------------------------------------------------------
sig = np.array([np.outer(hd[i], hd[i]) if nz[i] else Pf / 8 for i in range(NS)])
assert all(abs(np.trace(s) - 1) < 1e-13 for s in sig)


def Gam(p):
    return np.tensordot(p, sig, 1)


M3, _ = bath(3.0)
pi3 = gibbs(3.0)
dd = np.sqrt(pi3)
A = (M3 * dd[None, :]) / dd[:, None]
assert np.abs(A - A.T).max() < 1e-14                                  # reversible
ev, U = np.linalg.eigh(A)
order = np.argsort(-ev)
top = []
for k in order[:9]:
    v = U[:, k] * dd                                                  # right eigenvector of M
    par = float((U[flip, k] * U[:, k]).sum())
    vis = float(np.abs(Gam(v)).max())
    top.append((ev[k], par, vis))
assert abs(top[0][0] - 1) < 1e-13
assert abs(top[1][0] - 0.999919566) < 1e-9 and top[1][1] < -0.999 and top[1][2] < 1e-11
for t in top[2:5]:
    assert abs(t[0] - 0.999272191) < 1e-9 and t[1] < -0.999 and t[2] < 1e-11
for t in top[5:8]:
    assert abs(t[0] - 0.999212391) < 1e-9 and t[1] > 0.999 and t[2] > 1e-3
print("[2] beta = 3: persistence 0.999919566 (odd, |Gamma v| < 1e-11), triplet 0.999272191 "
      "(odd, invisible); first visible eigenvalue 0.999212391 (even triplet, |Gamma v| > 1e-3). "
      "Hidden asymptotic rate for a generic start: -ln 0.999212391 per step")

# ----------------------------------------------------------------------------
# 3. Exact orbit lumping and isotropic readout
# ----------------------------------------------------------------------------
edges = g["edges"]
adj = {i: set() for i in range(12)}
for i, j in edges:
    adj[i].add(j); adj[j].add(i)
auts = []


def bt(m):
    if len(m) == 12:
        auts.append(tuple(m)); return
    i = len(m)
    for c in range(12):
        if c not in m and all((m[j] in adj[c]) == (j in adj[i]) for j in range(i)):
            bt(m + [c])


bt([])
assert len(auts) == 120


def act(perm, mask):
    out = mask & (1 << 12)
    for i in range(12):
        if (mask >> i) & 1:
            out |= 1 << perm[i]
    return out


orbit = [-1] * NS
norb = 0
for i in range(NS):
    if orbit[i] >= 0:
        continue
    orbit[i] = norb
    stack = [i]
    while stack:
        u = stack.pop()
        for p in auts:
            m = act(p, masks[u])
            for mm in (m, m ^ FULL):
                w = index[mm]                      # KeyError if the group leaves the 444
                if orbit[w] < 0:
                    orbit[w] = norb; stack.append(w)
    norb += 1
assert norb == 5
G0, E1a, E1b, Z2, G2 = g["G0"], g["E1a"], g["E1b"], g["Z2"], g["G2"]
NAMES = ["ground", "E1b", "E1a", "h0", "barrier"]
KEYS = [G0, E1b, E1a, Z2, G2]
cid = [-1] * NS
for c, key in enumerate(KEYS):
    mem = classes[key]
    assert len({orbit[x] for x in mem}) == 1
    for x in mem:
        cid[x] = c
assert len({orbit[classes[k][0]] for k in KEYS}) == 5
size = [len(classes[k]) for k in KEYS]
assert size == [60, 120, 120, 24, 120]
LEV = [0, 1, 1, 2, 2]                                   # (H - Hmin) / (sqrt5 - 1)
for c, key in enumerate(KEYS):
    assert key[0] == g1 * LEV[c]
cnt = {}
for i, j, k in links:
    for u, w in ((i, j), (j, i)):
        cnt[(u, cid[w])] = cnt.get((u, cid[w]), 0) + 1
N = [[cnt.get((classes[KEYS[c]][0], c2), 0) for c2 in range(5)] for c in range(5)]
assert all(cnt.get((x, c2), 0) == N[cid[x]][c2] for x in range(NS) for c2 in range(5))
assert N == [[0, 4, 2, 0, 0], [2, 0, 0, 1, 2], [1, 0, 0, 0, 2], [0, 5, 0, 1, 0], [0, 2, 2, 0, 1]]
assert all(size[c] * N[c][c2] == size[c2] * N[c2][c] for c in range(5) for c2 in range(5))
# isotropic direction readout per orbit, exact: |h|^2 is constant on a class, so
# sum hhat hhat^T = (alpha P3 + beta P5)/|h|^2; the h = 0 orbit reads P/8.
P5VAL = []
for c, key in enumerate(KEYS):
    al, be = moments[key]
    nrm = key[1] + key[2]
    if nrm == ZERO:
        assert al == ZERO and be == ZERO
        P5VAL.append(None)                               # convention p0 (P/8: p0 = 1/2)
    else:
        P5VAL.append(key[2] / nrm)
        assert 4 * be / (size[c] * nrm) == key[2] / nrm  # Tr P5 (class average) = p5
assert P5VAL[0] == Q5(Fr(1, 4)) and P5VAL[1] == ZERO and P5VAL[2] == p5a and P5VAL[4] == Q5(Fr(1, 4))
print("[3] exact: the 5 source classes are exactly the orbits of Aut(icosahedron) (120) x "
      "<flip>; the bath is strongly lumpable onto them with link counts")
for c in range(5):
    print(f"      {NAMES[c]:8s} ({size[c]:3d}, level {LEV[c]}): {N[c]}")
print("    detailed balance size_c N_cc' = size_c' N_c'c holds exactly. For every orbit-invariant "
      "start pi_n stays invariant, Gamma(pi_n) = aP3 + bP5, and "
      "D(Gamma pi_n || Gamma pi_beta) = kl(p5_n || p5_beta), p5_n = sum_c w_c(n) p5_c with "
      "p5_c = (1/4, 0, p5a, p0, 1/4); the declared P/8 gives p0 = 1/2")

# float lumped chain, checked against the full 444 chain
g1f = 5 ** 0.5 - 1
p5af = float(p5a)


def chain(beta, dt=1 / 13):
    T = np.zeros((5, 5))
    for c in range(5):
        for c2 in range(5):
            if c != c2:
                T[c2, c] = dt * N[c][c2] / (1 + math.exp(beta * (LEV[c2] - LEV[c]) * g1f))
        T[c, c] = 1 - T[:, c].sum()
    return T


def gw(b):
    w = np.array(size, float) * np.exp(-b * g1f * np.array(LEV))
    return w / w.sum()


def kl(p, q):
    t = 0.0
    if p > 0:
        t += p * math.log(p / q)
    if p < 1:
        t += (1 - p) * math.log((1 - p) / (1 - q))
    return t


def Dq(r, s_ev, s_U):
    w = np.linalg.eigvalsh(r)
    w = w[w > 1e-15]
    keep = s_ev > 1e-12
    logs = (s_U[:, keep] * np.log(s_ev[keep])) @ s_U[:, keep].T
    return float((w * np.log(w)).sum() - np.trace(r @ logs))


def Dc(p, q):
    m = p > 0
    return float((p[m] * np.log(p[m] / q[m])).sum())


PV = np.array([0.25, 0.0, p5af, 0.5, 0.25])
Cm = np.zeros((5, NS))
for x in range(NS):
    Cm[cid[x], x] = 1
x = np.ones(NS) / NS
xl = Cm @ x
for _ in range(40):
    x = M3 @ x; xl = chain(3.0) @ xl
    assert np.abs(Cm @ x - xl).max() < 1e-14
    G_ = Gam(x)
    a, b = np.trace(P3f @ G_) / 4, np.trace(P5f @ G_) / 4
    assert np.abs(G_ - a * P3f - b * P5f).max() < 1e-14 and abs(4 * b - xl @ PV) < 1e-14
print("[3] float cross-check: the lumped 5-state chain reproduces the full 444 chain to 1e-14 and "
      "Gamma(pi_n) = aP3 + bP5 with 4b = p5_n along the beta = 3 trajectory from uniform")

# ----------------------------------------------------------------------------
# 5. Rigorous interval certificates for the backflow
# ----------------------------------------------------------------------------
SC = 1 << 320


def rd(x):                       # outward rounding to the grid 2^-320
    return Fr(math.floor(x * SC), SC)


def ru(x):
    return Fr(math.ceil(x * SC), SC)


class Iv:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        hi = lo if hi is None else hi
        assert lo <= hi
        self.lo, self.hi = rd(Fr(lo)), ru(Fr(hi))

    def __add__(s, o):
        o = o if isinstance(o, Iv) else Iv(o)
        return Iv(s.lo + o.lo, s.hi + o.hi)

    __radd__ = __add__

    def __sub__(s, o):
        o = o if isinstance(o, Iv) else Iv(o)
        return Iv(s.lo - o.hi, s.hi - o.lo)

    def __rsub__(s, o):
        return Iv(o) - s

    def __mul__(s, o):
        o = o if isinstance(o, Iv) else Iv(o)
        c = [s.lo * o.lo, s.lo * o.hi, s.hi * o.lo, s.hi * o.hi]
        return Iv(min(c), max(c))

    __rmul__ = __mul__

    def inv(s):
        assert s.lo > 0
        return Iv(1 / s.hi, 1 / s.lo)

    def __truediv__(s, o):
        o = o if isinstance(o, Iv) else Iv(o)
        return s * o.inv()


r5 = isqrt(5 * 10 ** 120)
S5 = Iv(Fr(r5, 10 ** 60), Fr(r5 + 1, 10 ** 60))
assert S5.lo ** 2 <= 5 <= S5.hi ** 2


def q5iv(z):
    return Iv(z.a) + Iv(z.b) * S5


def exp_iv(t):                   # e^t for an interval t with 0 <= t.lo, t.hi < 10
    assert 0 <= t.lo and t.hi < 10
    K = 120

    def taylor(u):
        s, term = Fr(0), Fr(1)
        for k in range(K + 1):
            s += term
            term = term * u / (k + 1)
        return s, term          # term = u^(K+1)/(K+1)!

    lo, _ = taylor(t.lo)
    hi, rem = taylor(t.hi)
    hi += rem / (1 - t.hi / (K + 2))
    return Iv(lo, hi)


DT = Fr(1, 13)


def chain_iv(beta):
    """Interval 5x5 lumped heat-bath matrix at beta (rational), dt = 1/13."""
    if beta == 0:
        up = dn = Iv(Fr(1, 2))
    else:
        Y = exp_iv(Iv(Fr(beta)) * (S5 - 1))             # e^{beta (sqrt5 - 1)}
        up = (Y + 1).inv()                               # dH = +g1
        dn = Y / (Y + 1)                                 # dH = -g1
    rate = {0: Iv(Fr(1, 2)), 1: up, -1: dn}
    T = [[None] * 5 for _ in range(5)]
    for c in range(5):
        out = Iv(0)
        for c2 in range(5):
            if c2 != c:
                T[c2][c] = Iv(DT * N[c][c2]) * rate[LEV[c2] - LEV[c]] if N[c][c2] else Iv(0)
                out = out + T[c2][c]
        T[c][c] = 1 - out
        assert T[c][c].lo > 0
    return T


def gibbs_iv(beta):
    if beta == 0:
        Yi = Iv(1)
    else:
        Yi = exp_iv(Iv(Fr(beta)) * (S5 - 1)).inv()        # e^{-beta g1}
    num = [Iv(size[c]) * (Yi * Yi if LEV[c] == 2 else (Yi if LEV[c] == 1 else Iv(1)))
           for c in range(5)]
    w = []
    for c in range(5):
        others = Iv(0)
        for c2 in range(5):
            if c2 != c:
                others = others + num[c2]
        w.append(Iv(num[c].lo / (num[c].lo + others.hi), num[c].hi / (num[c].hi + others.lo)))
    return w


def matvec(T, x):                # all entries >= 0
    return [Iv(sum(T[i][j].lo * x[j].lo for j in range(5)),
               sum(T[i][j].hi * x[j].hi for j in range(5))) for i in range(5)]


def dot_nonneg(w, v):
    return Iv(sum(a.lo * b.lo for a, b in zip(w, v)), sum(a.hi * b.hi for a, b in zip(w, v)))


def pvec(p0):
    return [q5iv(P5VAL[0]), Iv(0), q5iv(p5a), Iv(Fr(p0)), q5iv(P5VAL[4])]


def p5_traj(beta, x0, p0, nmax):
    T = chain_iv(beta)
    v = pvec(p0)
    x = [Iv(Fr(a)) for a in x0]
    out = []
    for _ in range(nmax + 1):
        out.append(dot_nonneg(x, v))
        x = matvec(T, x)
    q = dot_nonneg(gibbs_iv(beta), v)
    return out, q


def strict_rise(p, q, n):
    """kl(.||q) is strictly increasing on (q, 1): p_n > q and p_(n+1) > p_n, p < 1."""
    return q.hi < p[n].lo and p[n].hi < p[n + 1].lo and p[n + 1].hi < 1


uni = [Fr(s, NS) for s in size]
bar = [0, 0, 0, 0, 1]
# (a) cooling quench uniform -> beta = 3
pa, qa = p5_traj(3, uni, Fr(1, 2), 3)
assert all(strict_rise(pa, qa, n) for n in range(3))
fa = [kl(float(p.lo), float(qa.lo)) for p in pa]
print(f"[5a] RIGOROUS: uniform start (beta' = 0) relaxing in the beta = 3 bath: p5_beta in "
      f"[{float(qa.lo):.12f}, {float(qa.hi):.12f}] (width {float(qa.hi - qa.lo):.1e}); p5_n - p5_beta > 0 and "
      f"strictly increasing for n = 0..3, so the hidden KL rises "
      + " < ".join(f"{v:.7f}" for v in fa))
pp, qq = p5_traj(3, uni, 0, 1)
assert strict_rise(pp, qq, 0)
pp, qq = p5_traj(3, uni, 1, 1)
assert not strict_rise(pp, qq, 0) and pp[1].hi < pp[0].lo                # p0 = 1: falls first
print("[5a] the n = 0 -> 1 rise holds at p0 = 0 and p0 = 1/2; p5_n and p5_beta are affine in p0, so "
      "it holds for every h = 0 readout with p0 in [0, 1/2] (P/8 and the ground ratio 1/4 "
      "included). At p0 = 1 the quench readout first falls: this quench backflow is "
      "convention-dependent (float threshold printed in [6])")
# (b) barrier orbit at beta = 3, every p0
for p0 in (0, 1):
    pb, qb = p5_traj(3, bar, p0, 3)
    assert strict_rise(pb, qb, 2)
pb, qb = p5_traj(3, bar, Fr(1, 2), 3)
assert strict_rise(pb, qb, 2) and pb[0].hi < qb.lo                  # starts below, crosses
print(f"[5b] RIGOROUS: barrier-orbit start (H = -10, h != 0), beta = 3: p5 crosses p5_beta "
      f"(p5_0 = 1/4 < p5_beta) and then moves away: kl rises from n = 2 to n = 3 for every "
      f"p0 in [0, 1] (endpoint check of affine functions); p0 = 1/2: "
      f"{kl(float(pb[2].lo), float(qb.lo)):.7f} -> {kl(float(pb[3].lo), float(qb.lo)):.7f}")
# (c) barrier orbit at beta = 0 (exact data)
pc, qc = p5_traj(0, bar, Fr(1, 2), 11)
assert strict_rise(pc, qc, 10)
print(f"[5c] RIGOROUS: barrier-orbit start, beta = 0 (all rates 1/26, exact Q(sqrt5) data): "
      f"kl rises from n = 10 to n = 11 ({kl(float(pc[10].lo), float(qc.lo)):.3e} -> "
      f"{kl(float(pc[11].lo), float(qc.lo)):.3e}). No hidden H-theorem, even at infinite temperature")

# ----------------------------------------------------------------------------
# 4 + 6. Data processing and float scope tables
# ----------------------------------------------------------------------------
BETAS = (0.0, 1.0, 2.0, 2.25, 3.0, 4.0, 8.0)
reps = [classes[k][0] for k in KEYS]
table = {}
for beta in BETAS:
    M, _ = bath(beta)
    pib = gibbs(beta)
    s_ev, s_U = np.linalg.eigh(Gam(pib))
    for c, x0 in enumerate(reps):
        p = np.zeros(NS); p[x0] = 1
        prev = Dq(Gam(p), s_ev, s_U)
        dmin, back, step = prev, 0.0, 0.0
        for n in range(1, 400):
            p = M @ p
            cur = Dq(Gam(p), s_ev, s_U)
            assert cur <= Dc(p, pib) + 1e-9                          # data processing
            step = max(step, cur - prev)
            dmin = min(dmin, cur)
            back = max(back, cur - dmin)
            prev = cur
        table[(beta, c)] = (back, step)
# every point start on an orbit gives the same curve (A5 x inversion x flip covariance)
M, _ = bath(3.0)
s_ev, s_U = np.linalg.eigh(Gam(pi3))
for c in range(5):
    curves = []
    for x0 in classes[KEYS[c]][:6]:
        p = np.zeros(NS); p[x0] = 1
        cv = []
        for n in range(30):
            cv.append(Dq(Gam(p), s_ev, s_U)); p = M @ p
        curves.append(cv)
    assert np.abs(np.array(curves) - curves[0]).max() < 1e-10
print("[4] data processing D(Gamma pi_n || Gamma pi_beta) <= D(pi_n || pi_beta) verified along every "
      "point-start trajectory below (400 steps, 7 betas)")
print("[6] point starts (full 444 chain, float): cumulative hidden backflow max_n [D_n - min_(m<=n) D_m]")
print("      beta   " + "  ".join(f"{nm:>8s}" for nm in NAMES))
for beta in BETAS:
    print(f"      {beta:4.2f}   " + "  ".join(f"{table[(beta, c)][0]:8.2e}" for c in range(5)))
assert all(table[(b, 0)][0] < 1e-12 for b in BETAS)                    # ground: monotone
assert all(table[(b, 3)][0] > 1e-3 for b in BETAS)                     # h0: always backflow
assert table[(3.0, 1)][0] > 0.12 and table[(3.0, 1)][1] > 0.0138      # E1b probe of Q165
assert all(table[(b, 2)][0] < 1e-12 for b in BETAS if b <= 3)          # E1a: monotone to beta 3
assert table[(4.0, 2)][0] > 1e-3
assert all(table[(b, 1)][0] < 1e-12 for b in BETAS if b <= 2)          # E1b onset in (2, 2.25]
assert table[(2.25, 1)][0] > 1e-3
print(f"[6] the Q165 probe (one E1b configuration, beta = 3) is reproduced: D falls to its minimum "
      f"at n = 7, then rises by {table[(3.0, 1)][0]:.4f} in total (largest single step "
      f"{table[(3.0, 1)][1]:.4f}). Every point start on an orbit gives the same curve to 1e-10")
print("[6] quench grid (lumped, float): max single-step hidden KL rise for Gibbs(beta') -> bath beta")
QB = (-1.0, 0.0, 0.5, 1.0, 2.0, 3.0, 6.0, 40.0)
print("      beta \\ beta' " + " ".join(f"{b:>8.2f}" for b in QB))
for beta in (1.0, 2.0, 3.0, 6.0):
    row = []
    T = chain(beta)
    q = gw(beta) @ PV
    for b0 in QB:
        x = gw(b0); prev = kl(x @ PV, q); r = 0.0
        for n in range(3000):
            x = T @ x; cur = kl(x @ PV, q); r = max(r, cur - prev); prev = cur
        row.append(r)
        if b0 > beta:                                           # heating quench
            assert r < 1e-13
        if b0 <= 0 and beta >= 1:                               # cooling from beta' <= 0
            assert r > 1e-5
    print(f"      {beta:4.1f}           " + " ".join(f"{v:8.1e}" for v in row))
T = chain(3.0)
thr = None
for p0 in np.linspace(0, 1, 101):
    pv = np.array([0.25, 0.0, p5af, p0, 0.25]); q = gw(3.0) @ pv
    x = gw(0.0); prev = kl(x @ pv, q); r = 0.0
    for n in range(2000):
        x = T @ x; cur = kl(x @ pv, q); r = max(r, cur - prev); prev = cur
    if r < 1e-13 and thr is None:
        thr = p0
    if thr is not None:
        assert r < 1e-13                       # monotone above the threshold on the grid
assert thr is not None and 0.5 < thr < 0.7
print(f"[6] quench beta' = 0 -> beta = 3 on the p0 grid (step 0.01): backflow for p0 < {thr:.2f}, "
      f"monotone for p0 >= {thr:.2f}")
lam = np.sort(np.linalg.eigvals(chain(3.0)).real)[::-1]
assert abs(lam[1] - 0.92008058) < 1e-7
print(f"[6] on the grid: heating quenches (beta' > beta) are monotone; cooling quenches from "
      f"beta' <= 0 show backflow. Lumped (invariant-start) spectrum at beta = 3: "
      + ", ".join(f"{v:.8f}" for v in lam))

print("ALL CHECKS PASSED: Q166 THEOREM (flip-odd modes are Gamma-invisible; exact orbit lumping; "
      "hidden KL = binary kl on invariant starts; data-processing bound) + OBSTRUCTION (the hidden "
      "relative entropy is not monotone: rigorous rises for the beta' = 0 -> 3 quench (p0 <= 1/2), for the "
      "barrier orbit at beta = 3 for every h = 0 convention, and at beta = 0)")
