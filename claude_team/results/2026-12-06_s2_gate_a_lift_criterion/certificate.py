#!/usr/bin/env python3
"""s2 · P2.3 · the base slot: s3's criterion rho'_D(0) = 0 with Abar built from the lifts P_sigma instead of Q = Q2/2.

Abar^X_D = A5-Reynolds average of (I - X)ᵀ(I - X), X a chronology pulled to code coordinates through the signed
dictionary D (s3 hidden8 conventions). s3's criterion (s3 B4; s2.gate_a_c_structure Part E) is the first-order
stationarity of the channel ratio rho_D = y5/y3 of the native hidden-8 source at c = 0; at X = Q it holds on exactly
the bridge orbit (Q64 orbit 1, 8 classes). This certificate proves, exactly, on all 768 proper-A5 classes:

  Lemma 1 (lift algebra). Every lift is P_sigma = Q2/2 + (1/2) sum_x s_x E_x (s_x = (-1)^beta_x, one 2x2 block per x);
          QᵀQ = (I + X0)/2 (X0 flips history bit 0); the A5 twirl of one axis flip is (1/6) sum_j X_j. Hence, for every
          class D:  Abar^Q_D = E_sigma[Abar^sigma_D] - K/6,  K = Walsh weight (k on Walsh block k).
  Lemma 2 (first-order reduction at every lift). ker H = span{w0, w63}; Abar^sigma w0 = 0; the A5 average kills both
          native sources, so S5ᵀ Abar^sigma w63 = S3ᵀ Abar^sigma w63 = 0 for every lift. By the Schur complement on
          ker H, rho'(0+) = (9/8) F^sigma(D) with F = m1/18 - a/16 (first moments, twirl-blind), and
          F^sigma(D) = F^avg(D) + sum_x s_x gamma_x(D) is affine in the 32 lift signs.
  Theorem 3. F^Q = F^avg - 1/144 on every class, so s3's set Z^Q = {F^avg = 1/144} = the bridge orbit. But
          Z(sigma0) = Z(sigma1) = Z(avg) = empty: at both native lifts and at the lift average the criterion selects no
          class. On the bridge orbit F^avg = 1/144, F^sigma0 = -1/288, F^sigma1 = 5/288 (sigma1: a = 3/2, m1 = 2 = Q82 2d).
          The Q64 (Lik) lift of every class is evaluated too.
  Classification 4 (all 2^32 lifts x 768 classes, exact DP). The exact number N(D) of stationary lifts of every class;
          the census, the bridge-orbit values, the I/R/S behaviour, and the lifts making the whole bridge orbit
          stationary at once.

Run from this folder: python certificate.py   (exit 0 = every check passed)
Negative control:      python certificate.py --negative-control   (must exit 1)
"""
from __future__ import annotations

import pathlib
import sys
import time
from collections import Counter
from fractions import Fraction as Fr
from math import lcm

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-04_s3_channel_resolved_susceptibility"))
import hidden8 as h8  # noqa: E402  (s3's exact hidden-8 source construction, reused unmodified)
from cathedral_engine import histories  # noqa: E402

NEG = "--negative-control" in sys.argv
T0 = time.time()
NCHK = 0


def check(cond, msg):
    global NCHK
    if not bool(cond):
        print("FAIL:", msg)
        sys.exit(1)
    NCHK += 1
    print("  ok", msg)


N = 64
B = h8.build()
S3 = np.array(B["S3"], dtype=np.int64)
S5 = np.array(B["S5"], dtype=np.int64)
W = np.array(B["W"], dtype=np.int64)
H = np.array(B["H"], dtype=np.int64)
Q2 = histories.Q2().astype(np.int64)
CP = [np.array(p) for p in histories.a5_on_codes()]
classes = histories.a5_classes()
sel = histories.selected_orbit()
SEL = set(sel["classes"])
D0 = h8.D0
I64 = np.eye(N, dtype=np.int64)
pc = np.array([bin(h).count("1") for h in range(N)])
w0, w63 = W[:, 0], W[:, 63]
K3, K5 = S3 @ S3.T, S5 @ S5.T
trG3, trG5 = int(np.trace(S3.T @ S3)), int(np.trace(S5.T @ S5))
SIG0, SIG1 = histories.SIGMA0_BETA, histories.SIGMA1_BETA


def perm_matrix(f):
    P = np.zeros((N, N), dtype=np.int64)
    for h in range(N):
        P[h, f[h]] = 1
    return P


def twirl(Y):
    out = np.zeros((N, N), dtype=np.int64)
    for p in CP:
        out += Y[np.ix_(p, p)]
    return out


def code(Xh, D):
    return h8.code_kernel(Xh, D)


def a240_form(X2c):
    """240·Abar for the chronology X = X2c/2 given in code coordinates: twirl of (2I - X2c)ᵀ(2I - X2c)."""
    Y2 = 2 * I64 - X2c
    return twirl(Y2.T @ Y2)


def a240_avg(D):
    """240·E_sigma[Abar^sigma_D] = twirl of 4(2I - Q - Qᵀ) = twirl of (8I - 2 Q2 - 2 Q2ᵀ), code coordinates."""
    X = code(Q2, D)
    return twirl(8 * I64 - 2 * X - 2 * X.T)


def moments(A240):
    """(a, m1): first moments of Abar on the P5 and P3 sources (traces; Abar units)."""
    a = Fr(int(np.sum(S5 * (A240 @ S5))), 240 * trG5)
    m1 = Fr(int(np.sum(S3 * (A240 @ S3))), 240 * trG3)
    return a, m1


def Fcrit(a, m1):
    return m1 / 18 - a / 16


# ------------------------------------------------------------------------------------------------ Part 0
print("Part 0: provenance")
check(len(classes) == 768 and D0 in SEL and len(SEL) == 8 and sel["is_one_q24_orbit"],
      "768 proper-A5 classes; the bridge orbit (Q64 selection, orbit 1) is 8 classes, one Q24 orbit, containing D0")
check(np.array_equal(a240_form(code(Q2, D0)), np.array(h8.abar240(D0), dtype=np.int64)),
      "this certificate's Q-twirl equals s3's hidden8.abar240 on D0 (object-exact)")
Pi = {k: sum(np.outer(W[:, m], W[:, m]) for m in range(N) if pc[m] == k) for k in range(7)}
check(np.array_equal(Pi[2] @ S5, 64 * S5) and np.array_equal(Pi[3] @ S3, 64 * S3),
      "the native sources: S5 in Walsh 2 (H = 16), S3 in Walsh 3 (H = 18)")

# ------------------------------------------------------------------------------------------------ Part 1
print("Part 1: Lemma 1, the lift algebra (exact)")
P0, P1 = perm_matrix(histories.sigma_lift(SIG0)), perm_matrix(histories.sigma_lift(SIG1))
check(all(sorted(histories.sigma_lift(b)) == list(range(N)) and
          all(histories.sigma_lift(b)[h] in histories.succ(h) for h in range(N)) for b in (SIG0, SIG1)),
      "sigma0, sigma1 are permutations with sigma(h) in succ(h) (lifts of the two-successor rule)")
E = []
for x in range(32):
    u = np.zeros(N, dtype=np.int64); u[x], u[x + 32] = 1, -1
    v = np.zeros(N, dtype=np.int64); v[2 * x], v[2 * x + 1] = 1, -1
    E.append(np.outer(u, v))
Esum = sum(E)
check(np.array_equal(P0 + P1, Q2) and np.array_equal(P0 - P1, Esum),
      "P_sigma0 + P_sigma1 = Q2 and P_sigma0 - P_sigma1 = sum_x E_x, E_x = (e_x - e_{x+32})(e_{2x} - e_{2x+1})ᵀ")
loc = True
for y in range(32):
    sy = histories.sigma_lift(1 << y)
    rows = {y, y + 32}
    loc &= all(sy[h] == (histories.sigma_lift(SIG1)[h] if h in rows else histories.sigma_lift(SIG0)[h]) for h in range(N))
check(loc, "locality: flipping lift bit y changes exactly rows y, y+32 (sigma0 -> sigma1 there), for all 32 bits; so every "
      "one of the 2^32 lifts is P_sigma = Q2/2 + (1/2) sum_x s_x E_x with s_x = (-1)^beta_x")
X0h = perm_matrix([h ^ 1 for h in range(N)])
check(np.array_equal(Q2.T @ Q2, 2 * (I64 + X0h)), "QᵀQ = (I + X0)/2 exactly, X0 = flip of history bit 0 (Q2ᵀQ2 = 2(I + X0))")
Xc = [perm_matrix([s ^ (1 << j) for s in range(N)]) for j in range(6)]
Xsum = sum(Xc)
check(all(np.array_equal(twirl(Xc[j]), 10 * Xsum) for j in range(6)),
      "the A5 twirl of any single code-axis flip X_j is (1/6) sum_i X_i (sum over the 60 rotations = 10 sum_i X_i)")
Kw = (6 * I64 - Xsum)                                  # = 2K, K = Walsh weight
check(all(np.array_equal(Kw @ W[:, m], 2 * pc[m] * W[:, m]) for m in range(N)),
      "(6I - sum_j X_j)/2 = K is the Walsh weight operator (k on Walsh block k)")
A_Q, A_avg = {}, {}
okid = True
for D in classes:
    A_Q[D] = a240_form(code(Q2, D))
    A_avg[D] = a240_avg(D)
    okid &= np.array_equal(A_Q[D], A_avg[D] - 20 * Kw)   # 240·K/6 = 40K = 20·(2K)
check(okid, "every class: Abar^Q_D = E_sigma[Abar^sigma_D] - K/6 exactly (240·Abar^Q = 240·Abar^avg - 40K), "
      "with E_sigma the uniform average over the 2^32 lifts (= the form 2I - Q - Qᵀ)")

# ------------------------------------------------------------------------------------------------ Part 2
print("Part 2: Lemma 2, first-order reduction at every lift (exact)")
zero_modes = [m for m in range(N) if 2 * pc[m] * (6 - pc[m]) == 0]
check(zero_modes == [0, 63] and all(np.array_equal(H @ W[:, m], 2 * pc[m] * (6 - pc[m]) * W[:, m]) for m in range(N)),
      "ker H = span{w0, w63}; H = 2k(6-k) on Walsh k, so H+ = 1/16 on S5 and 1/18 on S3")
check(all(np.array_equal(w63[p], w63) for p in CP), "w63 (parity) is A5-invariant (Lemma 0 of s2.gate_a_dark_line_types)")
check(not sum(S5[p] for p in CP).any() and not sum(S3[p] for p in CP).any(),
      "the A5 average kills both native sources (sum_g P_g S = 0): no invariant vector in their 4-dim carriers")
check(all(np.array_equal(K5[np.ix_(p, p)], K5) and np.array_equal(K3[np.ix_(p, p)], K3) for p in CP),
      "S5S5ᵀ and S3S3ᵀ commute with every code rotation, so tr(Sᵀ R(M) S) = tr(Sᵀ M S): first moments are twirl-blind")
check(not (E[0] @ np.ones(N, dtype=np.int64)).any() and all(not (Ex.T @ np.ones(N, dtype=np.int64)).any() for Ex in E)
      and all(not (Ex @ np.ones(N, dtype=np.int64)).any() for Ex in E),
      "E_x 1 = E_xᵀ 1 = 0 for all x, so Abar^sigma w0 = 0 for every lift (every lift is stochastic)")
# direct exact cross-checks at the two native lifts, all classes
A_s0, A_s1 = {}, {}
ok_w = ok_mom = True
offd = Counter()
for D in classes:
    A_s0[D] = a240_form(2 * code(P0, D))
    A_s1[D] = a240_form(2 * code(P1, D))
    for A in (A_s0[D], A_s1[D], A_avg[D], A_Q[D]):
        ok_w &= not (A @ w0).any() and not (S5.T @ (A @ w63)).any() and not (S3.T @ (A @ w63)).any()
    for Pm, A in ((P0, A_s0[D]), (P1, A_s1[D])):
        X = code(Pm, D)
        Y = 2 * I64 - X - X.T
        ok_mom &= moments(A) == (Fr(int(np.sum(S5 * (240 * Y @ S5))), 240 * trG5),
                                 Fr(int(np.sum(S3 * (240 * Y @ S3))), 240 * trG3))
    offd[(bool((S3.T @ A_s0[D] @ S5).any()), bool((S3.T @ A_s1[D] @ S5).any()))] += 1
check(ok_w, "every class, at sigma0, sigma1, the lift average and Q: Abar w0 = 0 and S5ᵀ Abar w63 = S3ᵀ Abar w63 = 0 "
      "(the parity zero mode of H does not couple to the hidden source at first order)")
check(ok_mom, "every class, at sigma0 and sigma1: the twirled first moments equal the untwirled ones (exact)")
print("     classes by (S3ᵀ Abar S5 != 0 at sigma0, at sigma1):", dict(offd), "(off-diagonal; enters rho only at O(c^2))")
# float cross-check of the derivative formula on D0 (pseudo-inverse, finite difference); the proof is the Schur step
def rho_num(A240, cc):
    Kc = H.astype(float) + cc * A240.astype(float) / 240
    Kp = np.linalg.pinv(Kc, rcond=1e-12, hermitian=True)
    y5 = np.trace(S5.T @ Kp @ S5) / trG5
    y3 = np.trace(S3.T @ Kp @ S3) / trG3
    return y5 / y3
errs = []
for A in (A_s0[D0], A_s1[D0], A_avg[D0], A_Q[D0]):
    a, m1 = moments(A)
    hstep = 1e-3                                     # Richardson: 2·D(h) - D(2h) = rho'(0+) + O(h^2)
    r0, r1, r2 = rho_num(A, 0.0), rho_num(A, hstep), rho_num(A, 2 * hstep)
    fd = 2 * (r1 - r0) / hstep - (r2 - r0) / (2 * hstep)
    errs.append(abs(fd - 9 / 8 * float(Fcrit(a, m1))))
check(max(errs) < 1e-8, f"float cross-check on D0 (sigma0, sigma1, avg, Q): the Richardson difference quotient of the "
      f"pseudo-inverse ratio at c = 0+ matches (9/8)F within {max(errs):.1e} (not part of the proof)")

# ------------------------------------------------------------------------------------------------ Part 3
print("Part 3: Theorem 3, the native lifts and the lift average select nothing")
F = {}
for D in classes:
    F[D] = {k: Fcrit(*moments(A)) for k, A in (("Q", A_Q[D]), ("avg", A_avg[D]), ("s0", A_s0[D]), ("s1", A_s1[D]))}
check(all(F[D]["Q"] == F[D]["avg"] - Fr(1, 144) for D in classes),
      "every class: F^Q = F^avg - 1/144 (the branching term -K/6 contributes -(3/6)/18 + (2/6)/16 = -1/144)")
ZQ = {D for D in classes if F[D]["Q"] == 0}
check(ZQ == SEL, "Z^Q = {F^avg = 1/144} is exactly the bridge orbit (= s3 B4, re-derived through the lift identity)")
Zs0 = {D for D in classes if F[D]["s0"] == 0}
Zs1 = {D for D in classes if F[D]["s1"] == 0}
Zav = {D for D in classes if F[D]["avg"] == 0}
check(not Zs0 and not Zs1 and not Zav,
      "Z(sigma0) = Z(sigma1) = Z(lift average) = empty: at both native lifts and at the lift average, "
      "s3's criterion holds on no class")
check(all(F[D]["avg"] == Fr(1, 144) and F[D]["s0"] == Fr(-1, 288) and F[D]["s1"] == Fr(5, 288) for D in SEL),
      "bridge orbit: F^avg = 1/144, F^sigma0 = -1/288, F^sigma1 = 5/288 (none zero)")
check(moments(A_s1[D0]) == (Fr(3, 2), Fr(2)) and moments(A_avg[D0]) == (Fr(5, 3), Fr(2)) and
      moments(A_Q[D0]) == (Fr(4, 3), Fr(3, 2)),
      "D0: (a, m1) = (4/3, 3/2) at Q, (5/3, 2) at the lift average, (3/2, 2) at sigma1 (= Q82 2d: P5 16 + 3c/2, P3 18 + 2c)")
print("     classes with F > 0: sigma0", sum(F[D]["s0"] > 0 for D in classes), "| sigma1", sum(F[D]["s1"] > 0 for D in classes),
      "| lift average", sum(F[D]["avg"] > 0 for D in classes), "| Q", sum(F[D]["Q"] > 0 for D in classes), "(of 768)")

# affine data: gamma_x(D) with F^sigma = F^avg + sum_x s_x gamma_x
gam = {}
for D in classes:
    idx = histories.dictionary_index(D)
    g = []
    for x in range(32):
        a_, b_, c_, d_ = idx[x], idx[x + 32], idx[2 * x], idx[2 * x + 1]
        e3 = int(K3[c_, a_] - K3[c_, b_] - K3[d_, a_] + K3[d_, b_])
        e5 = int(K5[c_, a_] - K5[c_, b_] - K5[d_, a_] + K5[d_, b_])
        g.append(Fr(-e3, 18 * trG3) + Fr(e5, 16 * trG5))
    gam[D] = g
check(all(F[D]["s0"] == F[D]["avg"] + sum(gam[D]) and F[D]["s1"] == F[D]["avg"] - sum(gam[D]) for D in classes),
      "every class: the affine form F^sigma = F^avg + sum_x s_x gamma_x reproduces the twirled values at sigma0 and sigma1")
LCD = 1
for D in classes:
    LCD = lcm(LCD, F[D]["avg"].denominator, *[x.denominator for x in gam[D]])
check(LCD == 11520, "all gamma_x and F^avg are integers in units of 1/11520")
Gi = {D: [int(x * LCD) for x in gam[D]] for D in classes}
Ti = {D: int(-F[D]["avg"] * LCD) for D in classes}

# Q64's own lift (Lik): the maximisers of the conditioned likelihood form a subcube (tied bits free)
SH = histories.twirled_chronologies()
lik_stat = {}
for D in classes:
    S = SH[D]
    fixed, free = 0, []
    for x in range(32):
        base = (2 * x) % 64
        d1 = int(S[x, base] + S[x, base | 1]); d2 = int(S[x + 32, base] + S[x + 32, base | 1])
        v = [Fr(int(S[x, base | b]), d1) * Fr(int(S[x + 32, base | (1 ^ b)]), d2) for b in (0, 1)]
        if v[0] == v[1]:
            free.append(x)
        else:
            sx = 1 if v[0] > v[1] else -1                  # beta_x = 0 <-> s_x = +1
            fixed += sx * Gi[D][x]
    dp = Counter({fixed: 1})
    for x in free:
        nd = Counter()
        for s, n in dp.items():
            nd[s + Gi[D][x]] += n; nd[s - Gi[D][x]] += n
        dp = nd
    lik_stat[D] = (dp.get(Ti[D], 0), 2 ** len(free))
check(all(lik_stat[D] == (0, 1) for D in SEL), "bridge orbit: the Q64 lift is unique (sigma1) and not stationary")
Zlik = {D for D in classes if lik_stat[D][0] > 0}
print(f"     classes with a stationary Q64-maximising lift: {len(Zlik)}; on them (stationary, size of Lik cube):",
      dict(Counter(lik_stat[D] for D in Zlik)))
check(not (Zlik & SEL), "Z(Lik) does not meet the bridge orbit: Q64's own lift moves s3's stationary set off it")
orbs = histories.q24_orbits()
lik_orbs = [sorted(o) for o in orbs if set(o) & Zlik]
print("     Z(Lik) as Q24 orbits (classes in Z(Lik) / orbit):", [(min(o), len(set(o) & Zlik)) for o in lik_orbs])
LIKN = len(Zlik)

# ------------------------------------------------------------------------------------------------ Part 4
print("Part 4: Classification over all 2^32 lifts (exact subset-sum DP per class)")
Ncnt = {}
maxstates = 0
for D in classes:
    dp = Counter({0: 1})
    for v in Gi[D]:
        nd = Counter()
        for s, n in dp.items():
            nd[s + v] += n; nd[s - v] += n
        dp = nd
    maxstates = max(maxstates, len(dp))
    check_total = sum(dp.values()) == 2 ** 32
    if not check_total:
        check(False, "DP lost lifts")
    Ncnt[D] = dp.get(Ti[D], 0)
tot = sum(Ncnt.values())
pos = {D for D in classes if Ncnt[D] > 0}
print(f"     total stationary (class, lift) pairs: {tot}; classes with >= 1 stationary lift: {len(pos)}; "
      f"max DP states {maxstates}")
check(tot == 9661237568 and len(pos) == 620, "exactly 9,661,237,568 stationary (class, lift) pairs; 620 classes have "
      "at least one stationary lift, 148 have none")
check(sorted(Ncnt[D] for D in SEL) == [24689184] * 4 + [32007640] * 4,
      "bridge orbit: N = 32,007,640 stationary lifts on 4 classes and 24,689,184 on the other 4 (of 2^32)")
I_, R_, S_ = histories._Id, histories._Rd, histories._Sd
cls = histories.class_of
rev = histories.R_hist()
check(all(histories.dictionary_index(I_(D))[h] == histories.dictionary_index(D)[h ^ 63] and
          histories.dictionary_index(R_(D))[h] == histories.dictionary_index(D)[rev[h]] and
          histories.dictionary_index(S_(D))[h] == histories.dictionary_index(D)[h ^ 0b101010]
          for D in (D0, classes[1], classes[500]) for h in range(N)),
      "on dictionaries, I, R, S act as the history maps h^63, bit reversal, h^0b101010 (pull-back through D)")
lift_ok = lambda f: sorted(f) == list(range(N)) and all(f[h] in histories.succ(h) for h in range(N))  # noqa: E731
inv = lambda f: tuple(sorted(range(N), key=lambda h: f[h]))  # noqa: E731
conj = lambda f, a, b: tuple(b[f[a[h]]] for h in range(N))  # noqa: E731  h -> b(f(a(h)))
cmp63 = tuple(h ^ 63 for h in range(N)); m42 = tuple(h ^ 42 for h in range(N))
check(all(lift_ok(conj(histories.sigma_lift(b), cmp63, cmp63)) and lift_ok(inv(conj(histories.sigma_lift(b), rev, rev)))
          and not lift_ok(conj(histories.sigma_lift(b), m42, m42)) for b in (SIG0, SIG1, 0x12345678)),
      "I conjugates lifts to lifts, R conjugates lifts to inverses of lifts (same form 2I - P - Pᵀ), S does not "
      "conjugate a lift to a lift")
check(all(Ncnt[cls(I_(D))] == Ncnt[D] and Ncnt[cls(R_(D))] == Ncnt[D] for D in classes),
      "I and R preserve N(D) on every class")
Sbad = sum(1 for D in classes if Ncnt[cls(S_(D))] != Ncnt[D])
check(Sbad > 0 and all(Ncnt[cls(S_(D))] != Ncnt[D] for D in SEL),
      f"S does not preserve N ({Sbad} classes moved, the whole bridge orbit among them): the lift-level "
      "criterion is not Q24-covariant")
mx = max(Ncnt.values())
argmx = sorted(D for D in classes if Ncnt[D] == mx)
check(mx == 61171504 and len(argmx) == 4 and not (set(argmx) & SEL),
      f"max N = 61,171,504 on 4 classes {argmx}, none on the bridge orbit")
# joint: lifts making every bridge class stationary at once
vecs = sorted({tuple(Gi[D]) for D in SEL})
check(len(vecs) == 4 and len({Ti[D] for D in SEL}) == 1, "the 8 bridge classes carry 4 distinct gamma vectors, one target")
dp = Counter({(0, 0, 0, 0): 1})
for x in range(32):
    v = tuple(g[x] for g in vecs)
    nd = Counter()
    for s, n in dp.items():
        nd[tuple(a + b for a, b in zip(s, v))] += n
        nd[tuple(a - b for a, b in zip(s, v))] += n
    dp = nd
tgt = next(iter({Ti[D] for D in SEL}))
JOINT = dp.get((tgt,) * 4, 0)
check(JOINT == 177622, "exactly 177,622 of the 2^32 lifts make all 8 bridge classes stationary simultaneously")
# the stationary set moves under the lift involutions
moved = all(any(gam[D][y] != 0 for y in range(32)) for D in pos)
check(moved, "for every class with a stationary lift some lift involution tau_y has gamma_y != 0, so tau_y moves that "
      "lift off the stationary set: Z^sigma is not (Z_2)^32-invariant")
check(all(F[D]["avg"] != 0 for D in classes),
      "the (Z_2)^32-average of the lift-level criterion is F^avg, non-zero on every class: symmetrising over the lift "
      "involutions selects no class, and s3's Z^Q is the level set F^avg = 1/144, not F^avg = 0")

# ------------------------------------------------------------------------------------------------ Part 5
print("Part 5: Q61's symmetric lifts Fix<I,R,S> (64 lifts), every class")


def beta_of(f):
    return sum((f[x] & 1) << x for x in range(32))


def induced(b, kind):
    s = histories.sigma_lift(b)
    if kind == "I":
        f = tuple(s[h ^ 63] ^ 63 for h in range(N))
    elif kind == "S":
        f = tuple(s[h ^ 0b010101] ^ 0b101010 for h in range(N))
    else:                                                   # R: inverse of the reversal conjugate
        t = tuple(rev[s[rev[h]]] for h in range(N))
        f = [0] * N
        for h in range(N):
            f[t[h]] = h
        f = tuple(f)
    assert lift_ok(f), "induced map must send lifts to lifts (Q61 S0)"
    return beta_of(f)


def ctype(b):
    s, seen, cyc = histories.sigma_lift(b), set(), []
    for h in range(N):
        if h not in seen:
            k, L = h, 0
            while k not in seen:
                seen.add(k); k = s[k]; L += 1
            cyc.append(L)
    return tuple(sorted(cyc))


check(all(induced(1 << y, "I") == 1 << (y ^ 31) and induced(1 << y, "S") == 1 << (y ^ 0b10101) for y in range(32))
      and induced(0, "I") == 0 and induced(0, "S") == 0,
      "induced I and S act on beta as the bit permutations x -> x^31 and x -> x^21 (so |Fix I| = |Fix S| = 2^16, "
      "|Fix<I,S>| = 2^8: beta constant on the 8 orbits of x -> x^{0,31,21,10})")
orb8, seen = [], set()
for x in range(32):
    if x not in seen:
        o = {x, x ^ 31, x ^ 21, x ^ 10}; seen |= o; orb8.append(sorted(o))
cand = [sum(1 << x for i, o in enumerate(orb8) if (m >> i) & 1 for x in o) for m in range(256)]
FIX = [b for b in cand if induced(b, "R") == b]
ct = Counter(ctype(b) for b in FIX)
check(len(orb8) == 8 and len(FIX) == 64 and SIG0 in FIX and SIG1 in FIX and len(ct) == 62
      and sorted(ct.values()).count(2) == 2
      and ctype(SIG0) == tuple(sorted((1, 1, 2, 3, 3) + (6,) * 9)) and ctype(SIG1) == tuple(sorted((4,) + (12,) * 5)),
      "|Fix<I,R,S>| = 64, containing sigma0 (1^2·2·3^2·6^9) and sigma1 (4·12^5), with 62 distinct cycle types, two "
      "occurring twice (= Q61 S1, reconstructed)")
fixstat = {b: {D for D in classes if sum(Gi[D][x] if not (b >> x) & 1 else -Gi[D][x] for x in range(32)) == Ti[D]}
           for b in FIX}
fixD = Counter()
for b in FIX:
    for D in fixstat[b]:
        fixD[D] += 1
BSTAR = 0x08024010
SP = {D for D in SEL if D[1] == 3}                           # the S-partners of D0's half
check(len(fixD) == 192 and sum(fixD.values()) == 284,
      "on the 64 symmetric lifts: 192 classes have a stationary symmetric lift (284 stationary pairs)")
check(not fixstat[SIG0] and not fixstat[SIG1] and max(len(v) for v in fixstat.values()) == 20,
      "sigma0 and sigma1 make no class stationary; the best symmetric lift makes 20 classes stationary")
check(len(SP) == 4 and all(cls(S_(D)) in SP for D in SEL - SP)
      and {D for D in SEL if fixD[D] > 0} == SP and all(fixstat[b] & SEL <= SP for b in FIX)
      and {b for b in FIX if fixstat[b] & SEL} == {BSTAR} and fixstat[BSTAR] >= SP,
      "bridge orbit: no symmetric lift makes it stationary as a whole; exactly one, beta* = 0x08024010, makes the four "
      "S-partners of D0's half stationary, and D0's half (D0 included) has no stationary symmetric lift")
check(Counter(ctype(BSTAR)) == Counter({6: 4, 1: 2, 9: 2, 2: 1, 18: 1}),
      "beta* has cycle type 1^2·2·6^4·9^2·18")
NBSTAR = len(fixstat[BSTAR])
print(f"     beta* makes {NBSTAR} classes stationary in all; symmetric lifts by number of stationary classes:",
      dict(sorted(Counter(len(v) for v in fixstat.values()).items())))

if NEG:
    check(F[D0]["s1"] == 0, "NEGATIVE CONTROL: asserts D0 stationary at its Q64 lift sigma1 (false; must exit 1)")
print(f"\nALL {NCHK} CHECKS PASSED in {time.time() - T0:.1f} s (sandbox or CI; exact integer/rational arithmetic, one "
      "labelled float cross-check)")
