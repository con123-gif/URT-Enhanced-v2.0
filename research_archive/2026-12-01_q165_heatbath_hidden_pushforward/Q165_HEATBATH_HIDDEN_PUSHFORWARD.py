#!/usr/bin/env python3
"""Q165 [derive] (Gate E): the archived Q124a heat bath pushed through the Q101 face
source onto the hidden 4_3 + 4_5 carrier.

Original objects, rebuilt exactly and cross-checked against the archive:
  * Q101 (2026-11-14_q101_moving_arf/MOVING_ARF_DERIVATION.py): icosahedron in the
    Q101 vertex order, sorted-triple faces, C, L_face, P = I - C(C^T C)^-1 C^T,
    P3 = P(5-L)/2, P5 = P(L-3)/2, oriented face operator W; the source chart
    x = Pl s with Pl = Iico Iico^T (all-five portal, minimum-norm lift),
    f = (C x)^2 entrywise, h = P f, h3 = P3 f, h5 = P5 f.
    Pl is rebuilt exactly in Q(sqrt5) and compared with the ORIGINAL 2026-11-07
    harmonic_moments/whiten functions, executed unmodified.
  * Q124a (2026-11-14_q124_charged_barrier_extension): 13 contacts,
    H = sum_edges s_i s_j + phi c sum_i s_i, the 444 states with H <= -10, the
    1032 one-spin links, heat-bath rates q = 1/(1+exp(beta dH)), beta = 3,
    dt = 1/13, Kraus K_(y<-x) = sqrt(dt q)|y><x| (x) U_yx.
  * Q125a: the exact census of the 1032 link amplitudes f_x^T W f_y / 2 (regression
    tie to the archived sympy construction).
  * Q164: Delta = 3/20 - 80 pi/(1053 phi), KMS = (P3 + Delta^2 P5)/(4(1+Delta^2)).

What this certificate proves (see Q165_HEATBATH_HIDDEN_PUSHFORWARD.md):
  [2] exact hidden-source table on the 444 bath states: five classes; per state the
      4_5 fraction p5 = |h5|^2/|h|^2 is exactly 1/4 (ground, 60), p5a (120),
      0 (120), 1/4 (barrier, 120), undefined (h = 0, 24 states).
  [3] exact: each class second moment sum h h^T equals alpha P3 + beta P5 (no
      4_3/4_5 coherence). Every measure on the bath that depends only on H (every
      Gibbs state, every beta in R, every dt) is read out as aP3 + bP5 with
      p5 in [1/4, max level average] -- never the Delta^2 KMS state (p5 < 1e-4).
      Zero temperature: exactly (3 P3 + P5)/16, i.e. T_nat = P3 + P5/3.
  [4] the Q124a stationary readout at the declared beta = 3 (dt-independent).
  [5] no closed induced hidden map: same hidden source, different one-step readout.
  [6] the literal Q124a transport analogue: the source vanishes at 24 states
      (132 links have no transporter); any transport-type register coupling is
      mixed-unitary, hence unital, and does not fix KMS.
  [7] (conditional) the readout-reset register channel is non-unital; its fixed
      point has p5 -> 1/8 + p5a/6 exactly as T -> 0, and p5 ~ 0.263 at beta = 3.
Exit code non-zero on any failure.
"""
import math
import sys
from fractions import Fraction as Fr
from itertools import combinations, product
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from cathedral_engine.fields import Q5  # exact Q(sqrt5), exact sign()  # noqa: E402
from cathedral_engine.provenance import load_definitions, original_path  # noqa: E402

ZERO, ONE = Q5(0), Q5(1)
PHI = Q5(Fr(1, 2), Fr(1, 2))
R5 = Q5(0, 1)

# ----------------------------------------------------------------------------
# 0. Frozen constants and rigorous enclosures (as in Q164)
# ----------------------------------------------------------------------------
phi_f = (1 + 5 ** 0.5) / 2
Delta = 3 / 20 - 80 * math.pi / (1053 * phi_f)
q_kms = Delta ** 2 / (1 + Delta ** 2)


def arctan_inv_bounds(n, terms):
    acc = Fr(0)
    for k in range(terms):
        acc += Fr((-1) ** k, (2 * k + 1) * n ** (2 * k + 1))
    nxt = Fr(1, (2 * terms + 1) * n ** (2 * terms + 1))
    return acc - nxt, acc + nxt


a5, a239 = arctan_inv_bounds(5, 12), arctan_inv_bounds(239, 4)
pi_lo, pi_hi = 16 * a5[0] - 4 * a239[1], 16 * a5[1] - 4 * a239[0]
PI_LO, PI_HI = Fr(314159, 100000), Fr(31416, 10000)
assert PI_LO < pi_lo and pi_hi < PI_HI
R5_LO, R5_HI = Fr(2236, 1000), Fr(2237, 1000)
assert R5_LO ** 2 < 5 < R5_HI ** 2
PHI_LO, PHI_HI = (1 + R5_LO) / 2, (1 + R5_HI) / 2
D_LO = Fr(3, 20) - 80 * PI_HI / (1053 * PHI_LO)
D_HI = Fr(3, 20) - 80 * PI_LO / (1053 * PHI_HI)
assert 0 < D_LO < D_HI < Fr(1, 100) and D_LO <= Fr(Delta) <= D_HI
Q_KMS_HI = D_HI ** 2                      # q = D^2/(1+D^2) < D^2 < D_HI^2
assert Q_KMS_HI < Fr(1, 10 ** 4)
print(f"[0] rigorous: 0 < Delta < 1/100, so the KMS 4_5 population q = Delta^2/(1+Delta^2) "
      f"< 1e-4 (q = {q_kms:.6e})")

# ----------------------------------------------------------------------------
# 1. Exact Q101 geometry
# ----------------------------------------------------------------------------
V = ([(ZERO, Q5(a), PHI * b) for a, b in product((-1, 1), repeat=2)]
     + [(Q5(a), PHI * b, ZERO) for a, b in product((-1, 1), repeat=2)]
     + [(PHI * a, ZERO, Q5(b)) for a, b in product((-1, 1), repeat=2)])


def dot3(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross3(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def sub3(a, b):
    return tuple(x - y for x, y in zip(a, b))


edges = sorted((i, j) for i, j in combinations(range(12), 2)
               if dot3(sub3(V[i], V[j]), sub3(V[i], V[j])) == Q5(4))
faces = sorted(f for f in combinations(range(12), 3)
               if all((i, j) in edges for i, j in combinations(f, 2)))
assert len(edges) == 30 and len(faces) == 20
F20, N12 = range(20), range(12)
C = [[int(j in faces[i]) for j in N12] for i in F20]
L = [[3 if i == j else (-1 if len(set(faces[i]) & set(faces[j])) == 2 else 0) for j in F20]
     for i in F20]


def fmul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return [[sum((A[i][k] * B[k][j] for k in range(m) if A[i][k]), Fr(0)) for j in range(p)]
            for i in range(n)]


def finv(A):
    n = len(A)
    M = [[Fr(x) for x in row] + [Fr(int(i == j)) for j in range(n)] for i, row in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]
        M[c] = [x / pv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                fac = M[r][c]
                M[r] = [x - fac * y for x, y in zip(M[r], M[c])]
    return [row[n:] for row in M]


CT = [list(r) for r in zip(*C)]
Pv = fmul(fmul(C, finv(fmul(CT, C))), CT)
P = [[Fr(int(i == j)) - Pv[i][j] for j in F20] for i in F20]
P3 = [[x / 2 for x in r] for r in fmul(P, [[(5 if i == j else 0) - L[i][j] for j in F20] for i in F20])]
P5 = [[x / 2 for x in r] for r in fmul(P, [[L[i][j] - (3 if i == j else 0) for j in F20] for i in F20])]
cen = [tuple(sum((V[k][a] for k in f), ZERO) for a in range(3)) for f in faces]
W = [[0] * 20 for _ in F20]
for i in F20:
    for j in F20:
        chir = sum((dot3(V[k], cross3(cen[i], cen[j])) for k in set(faces[i]) & set(faces[j])), ZERO)
        W[i][j] = chir.sign()
Wf = [[Fr(x) for x in r] for r in W]
W2 = fmul(Wf, Wf)
assert all(W2[i][j] == -15 * P[i][j] for i in F20 for j in F20)                 # W^2 = -15 P
LW = fmul([[Fr(x) for x in r] for r in L], Wf)
WL = fmul(Wf, [[Fr(x) for x in r] for r in L])
assert all(LW[i][j] + WL[i][j] == 8 * W[i][j] for i in F20 for j in F20)       # LW + WL = 8W
PP3, PP5 = fmul(P3, P3), fmul(P5, P5)
assert PP3 == P3 and PP5 == P5 and all(x == 0 for r in fmul(P3, P5) for x in r)
assert sum(P3[i][i] for i in F20) == 4 and sum(P5[i][i] for i in F20) == 4
assert all(P3[i][j] + P5[i][j] == P[i][j] for i in F20 for j in F20)
# P3 W P5 + P5 W P3 = W  (W swaps the quartets)
sw = [[a + b for a, b in zip(r1, r2)] for r1, r2 in zip(fmul(fmul(P3, Wf), P5), fmul(fmul(P5, Wf), P3))]
assert all(sw[i][j] == W[i][j] for i in F20 for j in F20)
print("[1] exact Q101 face geometry: P3, P5 rank-4 projectors, W^2 = -15P, LW + WL = 8W, "
      "W = P3 W P5 + P5 W P3")

# Pl = Iico Iico^T: spectral projectors of the vertex adjacency for sqrt5 (l=1) and -1 (l=2)
Aint = [[int((min(i, j), max(i, j)) in edges) for j in N12] for i in N12]
I12 = [[Q5(int(i == j)) for j in N12] for i in N12]


def qmul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    out = []
    for i in range(n):
        row = []
        for j in range(p):
            acc = ZERO
            for k in range(m):
                a = A[i][k]
                if a:
                    acc = acc + B[k][j] * a
            row.append(acc)
        out.append(row)
    return out


def spectral_projector(lam, spectrum):
    M = I12
    for mu in spectrum:
        if mu != lam:
            shift = [[Q5(Aint[i][j]) - (mu if i == j else ZERO) for j in N12] for i in N12]
            M = qmul(M, shift)
            inv = ONE / (lam - mu)
            M = [[x * inv for x in r] for r in M]
    return M


spec = [Q5(5), R5, Q5(-1), -R5]
Pl = [[a + b for a, b in zip(r1, r2)] for r1, r2 in
      zip(spectral_projector(R5, spec), spectral_projector(Q5(-1), spec))]
assert qmul(Pl, Pl) == Pl and all(Pl[i][j] == Pl[j][i] for i in N12 for j in N12)
assert sum((Pl[i][i] for i in N12), ZERO) == Q5(8)
AQ = [[Q5(x) for x in r] for r in Aint]
assert qmul(AQ, Pl) == qmul(Pl, AQ)
ns = load_definitions(original_path("joint_action_2026_11_07"),
                      ["phi", "names", "verts", "build_faces", "whiten", "unitrows", "harmonic_moments"])
Vf = np.array([[float(c) for c in v] for v in V])
assert np.abs(Vf - np.asarray(ns["verts"]["icosahedron"], float)).max() < 1e-12
Iico = ns["whiten"](ns["harmonic_moments"](Vf))
Plf = np.array([[float(x) for x in r] for r in Pl])
assert np.abs(Iico @ Iico.T - Plf).max() < 1e-12
print("[1] exact Pl = P_(sqrt5) + P_(-1) (rank 8, in Q(sqrt5)) equals Iico Iico^T built by the "
      "ORIGINAL 2026-11-07 harmonic_moments/whiten, max diff "
      f"{np.abs(Iico @ Iico.T - Plf).max():.1e}")

# ----------------------------------------------------------------------------
# 1c. Q124a bath states and links, Q125a census
# ----------------------------------------------------------------------------
E_out = {}
states = []                                   # (mask, s, c, H as Q5)
for mask in range(8192):
    s = [1 - 2 * ((mask >> i) & 1) for i in N12]
    c = 1 - 2 * ((mask >> 12) & 1)
    e = sum(s[i] * s[j] for i, j in edges)
    H = Q5(e) + PHI * (c * sum(s))
    if H <= Q5(-10):
        states.append((mask, s, c, H))
masks = [m for m, *_ in states]
index = {m: i for i, m in enumerate(masks)}
NS = len(states)
links = [(index[x], index[x ^ (1 << k)], k) for x in masks for k in range(13)
         if (x ^ (1 << k)) in index and x < (x ^ (1 << k))]
assert NS == 444 and len(links) == 1032
# connectivity
seen, stack = {0}, [0]
nbr = [[] for _ in range(NS)]
for i, j, k in links:
    nbr[i].append(j); nbr[j].append(i)
while stack:
    u = stack.pop()
    for w in nbr[u]:
        if w not in seen:
            seen.add(w); stack.append(w)
assert len(seen) == NS

CPl = qmul([[Q5(x) for x in r] for r in C], Pl)          # 20 x 12 over Q(sqrt5)
fcache = {}


def face_source(s):
    key = tuple(s)
    if key not in fcache:
        x = [sum(((CPl[i][j] if s[j] > 0 else -CPl[i][j]) for j in N12), ZERO) for i in F20]
        fcache[key] = [z * z for z in x]
    return fcache[key]


fsrc = [face_source(s) for _, s, _, _ in states]
census = {}
for i, j, k in links:
    fW = [sum((fsrc[i][a] * W[a][b] for a in F20 if W[a][b]), ZERO) for b in F20]
    J = sum((fW[b] * fsrc[j][b] for b in F20), ZERO) * Fr(1, 2)
    key = (k == 12, J.a, J.b)
    census[key] = census.get(key, 0) + 1
expect = {(False, Fr(0), Fr(-8, 5)): 240, (False, Fr(0), Fr(8, 5)): 240,
          (False, Fr(0), Fr(0)): 240, (False, Fr(4), Fr(12, 5)): 120,
          (False, Fr(-4), Fr(-12, 5)): 120, (True, Fr(0), Fr(0)): 72}
assert census == expect, census
print("[1] Q124a bath: 444 states, 1032 links, connected; Q125a census of f_x^T W f_y/2 "
      "reproduced exactly (240/240/240/120/120 + 72 centre zeros)")

# ----------------------------------------------------------------------------
# 2. Exact hidden-source table
# ----------------------------------------------------------------------------
def fvec(Mx, f):
    return [sum((Mx[i][j] * f[j] for j in F20 if Mx[i][j]), ZERO) for i in F20]


def sq(v):
    return sum((z * z for z in v), ZERO)


Hmin = min(H for *_, H in states)
assert Hmin == Q5(-6) - 4 * PHI
g1 = R5 - 1                                   # first gap sqrt5 - 1 = 2/phi
h3s, h5s, n3s, n5s = [], [], [], []
for f in fsrc:
    a3, a5 = fvec(P3, f), fvec(P5, f)
    h3s.append(a3); h5s.append(a5); n3s.append(sq(a3)); n5s.append(sq(a5))
levels = {}
for idx_, (_, s, c, H) in enumerate(states):
    levels.setdefault(H - Hmin, []).append(idx_)
assert sorted(levels) == [ZERO, g1, 2 * g1]
assert [len(levels[k]) for k in sorted(levels)] == [60, 240, 144]
classes = {}
for idx_ in range(NS):
    classes.setdefault((states[idx_][3] - Hmin, n3s[idx_], n5s[idx_]), []).append(idx_)
assert len(classes) == 5
tab = {}
for (lev, a, b), mem in classes.items():
    tab[(lev, a, b)] = len(mem)
G0 = (ZERO, Q5(Fr(32, 5)), Q5(Fr(32, 15)))
G2 = (2 * g1, Q5(Fr(32, 5)), Q5(Fr(32, 15)))
Z2 = (2 * g1, ZERO, ZERO)
e1 = [k for k in classes if k[0] == g1]
assert tab[G0] == 60 and tab[G2] == 120 and tab[Z2] == 24 and len(e1) == 2
(E1a,) = [k for k in e1 if k[2] != ZERO]
(E1b,) = [k for k in e1 if k[2] == ZERO]
assert tab[E1a] == 120 and tab[E1b] == 120 and E1a[2] == Q5(Fr(112, 15))
n3a, n3b = E1a[1], E1b[1]
assert n3a + n3b == Q5(Fr(272, 25))
p5a = E1a[2] / (n3a + E1a[2])
print("[2] exact hidden face-source classes on the 444 bath states (|h3|^2, |h5|^2):")
print(f"      ground  H=-6-4phi  60: (32/5, 32/15)            p5 = 1/4")
print(f"      E1a     H=-8-2phi 120: ({n3a}, 112/15)  p5 = {p5a} = {float(p5a):.12f}")
print(f"      E1b     H=-8-2phi 120: ({n3b}, 0)        p5 = 0 (pure 4_3)")
print(f"      barrier H=-10     120: (32/5, 32/15)            p5 = 1/4")
print(f"      barrier H=-10      24: (0, 0)                   h = 0")
# the 24 zero-source states are exactly the inversion-odd outer words (M = 0), both centres
anti = {}
for i in N12:
    for j in N12:
        if all((V[i][a] + V[j][a]).is_zero() for a in range(3)):
            anti[i] = j
odd = [idx_ for idx_, (_, s, _, _) in enumerate(states) if all(s[anti[i]] == -s[i] for i in N12)]
assert sorted(odd) == sorted(classes[Z2])
print("[2] the 24 h = 0 states are exactly the inversion-odd outer words s(-v) = -s(v) "
      "(both centre values): their lift is pure l = 1, whose square has no hidden part")

# ----------------------------------------------------------------------------
# 3. Exact class second moments and the readout theorem
# ----------------------------------------------------------------------------
P3q = [[Q5(x) for x in r] for r in P3]
P5q = [[Q5(x) for x in r] for r in P5]
moments = {}
for key, mem in classes.items():
    S2 = [[ZERO] * 20 for _ in F20]
    for idx_ in mem:
        h = [a + b for a, b in zip(h3s[idx_], h5s[idx_])]
        nzi = [i for i in F20 if h[i]]
        for i in nzi:
            hi = h[i]
            row = S2[i]
            for j in nzi:
                row[j] = row[j] + hi * h[j]
    alpha = sum((P3q[i][j] * S2[j][i] for i in F20 for j in F20 if P3[i][j]), ZERO) * Fr(1, 4)
    beta = sum((P5q[i][j] * S2[j][i] for i in F20 for j in F20 if P5[i][j]), ZERO) * Fr(1, 4)
    assert all(S2[i][j] == P3q[i][j] * alpha + P5q[i][j] * beta for i in F20 for j in F20)
    moments[key] = (alpha, beta)
print("[3] exact: for every class, sum_x h_x h_x^T = alpha P3 + beta P5 (no 4_3/4_5 coherence, "
      "isotropic on each quartet)")
# level averages of p5 (direction readout: average of per-state p5 over nonzero states;
# intensity readout: sum |h5|^2 / sum |h|^2)
dir_avg, int_avg = {}, {}
for lev in sorted(levels):
    ks = [k for k in classes if k[0] == lev and (k[1] + k[2])]
    cnt = sum(len(classes[k]) for k in ks)
    dir_avg[lev] = sum(((k[2] / (k[1] + k[2])) * len(classes[k]) for k in ks), ZERO) / cnt
    int_avg[lev] = (sum((k[2] * len(classes[k]) for k in ks), ZERO)
                    / sum(((k[1] + k[2]) * len(classes[k]) for k in ks), ZERO))
assert dir_avg[ZERO] == Q5(Fr(1, 4)) and int_avg[ZERO] == Q5(Fr(1, 4))
assert dir_avg[2 * g1] == Q5(Fr(1, 4)) and int_avg[2 * g1] == Q5(Fr(1, 4))
assert dir_avg[g1] == p5a / 2 and int_avg[g1] == Q5(Fr(35, 86))
lo = min(min(dir_avg.values()), min(int_avg.values()))
hi = max(max(dir_avg.values()), max(int_avg.values()))
assert lo == Q5(Fr(1, 4)) and hi == p5a / 2
assert Q5(Fr(1, 4)) > Q5(Q_KMS_HI)
print(f"[3] level averages of p5: ground 1/4, E1 level {p5a / 2} (direction) / 35/86 (intensity), "
      f"barrier 1/4. Every H-dependent measure (all Gibbs states, all beta in R, every dt) reads out "
      f"p5 in [1/4, {float(hi):.6f}]; KMS needs p5 < 1e-4: EXCLUDED")
print("[3] zero temperature: every state on the ground orbit has p5 = 1/4 exactly; the symmetric "
      "ground readout is exactly (3 P3 + P5)/16, i.e. T_nat = P3 + (1/3) P5 "
      "(hidden Boltzmann ratio 1/3, b = ln(3)/2 per unit L-gap)")
a0, b0 = moments[G0]
assert b0 / a0 == Q5(Fr(1, 3))
# KMS does lie in the convex hull of source states, but only at a tuned weight:
# (1 - 4q) uniform(E1b) + 4q uniform(ground) reads out exactly as KMS (direction readout).
P3n = np.array([[float(x) for x in r] for r in P3])
P5n = np.array([[float(x) for x in r] for r in P5])
assert moments[E1b][1] == ZERO
lam = 4 * q_kms
mix = (1 - lam) * P3n / 4 + lam * (3 * P3n + P5n) / 16
assert np.abs(mix - (P3n + Delta ** 2 * P5n) / (4 * (1 + Delta ** 2))).max() < 1e-15
print("[3] KMS is reachable only as the tuned non-equilibrium mixture (1-4q) uniform(E1b) + "
      "4q uniform(ground): a fitted weight, not a bath state")

# lift robustness (float): ground-orbit p5 for other A5-equivariant lifts x = P_lift s
Af = np.array(Aint, float)


def proj_f(lam_):
    Mx = np.eye(12)
    for mu in (5.0, 5 ** 0.5, -1.0, -5 ** 0.5):
        if abs(mu - lam_) > 1e-9:
            Mx = Mx @ (Af - mu * np.eye(12)) / (lam_ - mu)
    return Mx


Pv1, Pv3, Pv5, Pv3p = (proj_f(x) for x in (5.0, 5 ** 0.5, -1.0, -5 ** 0.5))
Cn = np.array(C, float)
ground_idx = classes[G0]
lift_p5 = {}
for name, PL in (("Pl (Q101)", Pv3 + Pv5), ("raw s", np.eye(12)), ("Pl + P3'", Pv3 + Pv5 + Pv3p),
                 ("P5 + P3'", Pv5 + Pv3p), ("P5 only", Pv5), ("P3 only", Pv3)):
    vals = []
    for i in ground_idx:
        ff = (Cn @ PL @ np.array(states[i][1], float)) ** 2
        a3, a5 = ((P3n @ ff) ** 2).sum(), ((P5n @ ff) ** 2).sum()
        vals.append(a5 / (a3 + a5) if a3 + a5 > 1e-12 else -1.0)
    lift_p5[name] = (min(vals), max(vals))
for name in ("Pl (Q101)", "raw s", "Pl + P3'", "P5 + P3'"):
    assert abs(lift_p5[name][0] - 0.25) < 1e-12 and abs(lift_p5[name][1] - 0.25) < 1e-12
assert abs(lift_p5["P5 only"][0] - 1) < 1e-12 and lift_p5["P3 only"] == (-1.0, -1.0)
print("[3] lift robustness on the ground orbit: p5 = 1/4 for x = Pl s, x = s, x = (Pl + P3')s, "
      "x = (P5 + P3')s; pure l = 2 gives p5 = 1; pure l = 1 gives h = 0")

# ----------------------------------------------------------------------------
# float objects for the dynamical statements
# ----------------------------------------------------------------------------
Pf = np.array([[float(x) for x in r] for r in P])
P3f = np.array([[float(x) for x in r] for r in P3])
P5f = np.array([[float(x) for x in r] for r in P5])
Hf = np.array([float(H) for *_, H in states])
hv = np.array([[float(a + b) for a, b in zip(h3s[i], h5s[i])] for i in range(NS)])
nn = (hv ** 2).sum(1)
nz = nn > 1e-12
assert nz.sum() == 420
hd = np.where(nz[:, None], hv / np.sqrt(np.where(nz, nn, 1.0))[:, None], 0.0)
p5s = np.array([float(n5s[i] / (n3s[i] + n5s[i])) if nz[i] else np.nan for i in range(NS)])
Jf = np.array(W, float) / math.sqrt(15)
kms = (P3f + Delta ** 2 * P5f) / (4 * (1 + Delta ** 2))


def bath(beta, dt=1 / 13):
    M = np.zeros((NS, NS))
    for i, j, k in links:
        M[j, i] += dt / (1 + math.exp(beta * (Hf[j] - Hf[i])))
        M[i, j] += dt / (1 + math.exp(beta * (Hf[i] - Hf[j])))
    r = M.sum(0)
    assert r.max() <= 1 + 1e-12
    return M + np.diag(1 - r), r / dt


def gibbs(beta):
    w = np.exp(-beta * (Hf - Hf.min()))
    return w / w.sum()


def readout(pi, mode):
    w = pi * nz * (1.0 if mode == "int" else 1.0 / np.where(nz, nn, 1.0))
    G = (hv.T * w) @ hv
    return G / np.trace(G)


# ----------------------------------------------------------------------------
# 4. The Q124a stationary readout at the declared beta = 3
# ----------------------------------------------------------------------------
for dt in (1 / 13, 1 / 26):
    M, r = bath(3.0, dt)
    pi = gibbs(3.0)
    assert np.abs(M @ pi - pi).max() < 1e-15 and np.abs(M.sum(0) - 1).max() < 1e-14
out = {}
for mode in ("dir", "int"):
    G = readout(gibbs(3.0), mode)
    a, b = np.trace(P3f @ G) / 4, np.trace(P5f @ G) / 4
    assert np.abs(G - (a * P3f + b * P5f)).max() < 1e-14
    out[mode] = (4 * b, b / a)
    assert 0.25 < 4 * b < 0.27
print(f"[4] Q124a (beta = 3, dt = 1/13 or 1/26: same Gibbs state) readout = aP3 + bP5 with "
      f"p5 = {out['dir'][0]:.10f} (direction) / {out['int'][0]:.10f} (intensity); "
      f"ratio b/a = {out['dir'][1]:.6f} vs KMS Delta^2 = {Delta ** 2:.3e}")

# ----------------------------------------------------------------------------
# 5. No closed induced hidden map (the readout is not Markov)
# ----------------------------------------------------------------------------
M3, r3 = bath(3.0)
best = 0.0
groups = {}
for i in range(NS):
    if nz[i]:
        groups.setdefault(tuple(np.round(hv[i], 9)), []).append(i)
for mem in groups.values():
    outs = [(hv.T * M3[:, i]) @ hv for i in mem]
    for a_ in range(1, len(outs)):
        best = max(best, np.abs(outs[a_] - outs[0]).max())
assert best > 1e-2
print(f"[5] states with identical hidden source have one-step readouts differing by up to "
      f"{best:.4f} (>> 1e-12 rounding): Gamma(M x) is not a function of Gamma(x), so no linear "
      f"(let alone CPTP) hidden map Phi with Phi o Gamma = Gamma o M exists")

# ----------------------------------------------------------------------------
# 6. The literal Q124a transport analogue
# ----------------------------------------------------------------------------
zl = [(i, j) for i, j, k in links if not (nz[i] and nz[j])]
assert len(zl) == 132
dots = [hd[i] @ hd[j] for i, j, k in links if nz[i] and nz[j]]
assert len(dots) == 900 and min(dots) > 0.01


def min_rotation(u, w):
    """Shortest rotation of R^20 taking unit u to unit w (identity off span{u, w})."""
    cth = float(u @ w)
    if cth > 1 - 1e-14:
        return np.eye(20)
    e2 = w - cth * u
    e2 /= np.linalg.norm(e2)
    sth = math.sqrt(max(0.0, 1 - cth * cth))
    R = np.eye(20) - np.outer(u, u) - np.outer(e2, e2)
    R += cth * (np.outer(u, u) + np.outer(e2, e2)) + sth * (np.outer(e2, u) - np.outer(u, e2))
    return R


Utheta = math.cos(2 * math.pi / phi_f ** 2) * Pf + math.sin(2 * math.pi / phi_f ** 2) * Jf
Utheta += np.eye(20) - Pf
pi3 = gibbs(3.0)
w8, Q8 = np.linalg.eigh(Pf)
Q8 = Q8[:, w8 > 0.5]
kms8 = Q8.T @ kms @ Q8
for name, fill in (("identity", np.eye(20)), ("U_theta", Utheta)):
    # reduced register channel at bath stationarity, as a 64 x 64 superoperator on the hidden block
    S8 = np.kron(np.eye(8), np.eye(8)) * float(sum(pi3[x] * M3[x, x] for x in range(NS)))
    for i, j, k in links:
        if nz[i] and nz[j]:
            R = min_rotation(hd[i], hd[j])
            assert np.abs(R @ hd[i] - hd[j]).max() < 1e-12 and np.abs(R.T @ R - np.eye(20)).max() < 1e-12
            assert np.abs(R @ Pf - Pf @ R).max() < 1e-12          # preserves the hidden carrier
        else:
            R = fill
        R8 = Q8.T @ R @ Q8
        S8 += pi3[i] * M3[j, i] * np.kron(R8, R8) + pi3[j] * M3[i, j] * np.kron(R8.T, R8.T)
    vec = lambda X: X.reshape(-1)
    assert np.abs(S8 @ vec(np.eye(8) / 8) - vec(np.eye(8) / 8)).max() < 1e-14      # unital
    dev = np.abs(S8 @ vec(kms8) - vec(kms8)).max()
    assert dev > 1e-5                                                         # KMS not fixed
    ev = np.sort(np.abs(np.linalg.eigvals(S8)))[::-1]
    assert abs(ev[0] - 1) < 1e-12 and ev[1] < 1 - 1e-5                       # unique fixed point
    X = vec(kms8)
    for _ in range(3000):
        X = S8 @ X
    assert np.abs(X - vec(np.eye(8) / 8)).max() < 1e-6
    print(f"[6]   fill {name}: one-step |Phi(KMS) - KMS| = {dev:.3e}; second eigenvalue modulus "
          f"{ev[1]:.8f} < 1; Phi^3000(KMS) -> P/8 (p5 -> 1/2)")
print("[6] transport analogue of Q124a: h = 0 on 24 states, so 132 of 1032 links have no "
      "transporter; on the other 900 the shortest rotation exists (min cos "
      f"{min(dots):.4f} > 0). With either unitary fill the reduced register channel is "
      "mixed-unitary with UNIQUE fixed point P/8: it heats KMS to infinite temperature")

# ----------------------------------------------------------------------------
# 7. (conditional) readout-reset register: non-unital, fixed point = inflow-weighted readout
# ----------------------------------------------------------------------------
p5_lim = Q5(Fr(1, 8)) + p5a / 6
# exact T -> 0 inflow weights: ground 60 x 6 links, E1a 120 x 1, E1b 120 x 2
deg = {}
for i, j, k in links:
    for u, w in ((i, j), (j, i)):
        lu = states[u][3] - Hmin
        lw = states[w][3] - Hmin
        if lu == ZERO and lw == g1:
            deg[u] = deg.get(u, 0) + 1
assert len(deg) == 60 and set(deg.values()) == {6}
for beta, tol in ((40.0, 1e-12), (3.0, None)):
    M, r = bath(beta)
    pi = gibbs(beta)
    inflow = pi * r * nz
    rho = (hd.T * inflow) @ hd / inflow.sum()
    a, b = np.trace(P3f @ rho) / 4, np.trace(P5f @ rho) / 4
    assert np.abs(rho - (a * P3f + b * P5f)).max() < 1e-14
    if tol:
        assert abs(4 * b - float(p5_lim)) < tol
    else:
        p5_b3 = 4 * b
print(f"[7] conditional readout-reset channel tau -> (1-k)tau + k rho_in (k = dt <r>): non-unital, "
      f"unique fixed point rho_in = aP3 + bP5; p5 -> 1/8 + p5a/6 = {float(p5_lim):.10f} exactly as "
      f"T -> 0; p5 = {p5_b3:.10f} at beta = 3. Not KMS")

print("ALL CHECKS PASSED: Q165 OBSTRUCTION (no closed or thermalising induced hidden channel; "
      "Delta^2 KMS excluded for every H-dependent bath state) + THEOREM (exact native hidden "
      "readout; T = 0 ratio exactly 1/3)")
