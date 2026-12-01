#!/usr/bin/env python3
"""Hidden-transfer channel audit: T = P3 + Delta^2 P5, B = P3 + Delta P5,
rotating transfer A0 = (pi/e) U_theta (P3 + Delta^(1/12) P5).

Original operators: the 2026-11-07 all-in-one construction
(research_archive/2026-11-07_spinning_whole_machine/cathedral_all_in_one.py),
rebuilt here with the same cellular code (no sympy import), then checked in
exact rational arithmetic (fractions.Fraction).

What this certificate proves (see HIDDEN_TRANSFER_CHANNEL_AUDIT.md):
  C  classical: 1^T P = 1^T K = 0 exactly, so T, B, A0 have zero column sums
     in the native face basis; being nonzero, none is (sub)stochastic.
  A  any CPTP map on the hidden carrier with B as a Kraus operator and the
     KMS state rho = T / Tr T stationary conserves the 4_3 / 4_5 populations
     for every input; KMS is then never an attractor.
  B  the declared rotating transfer has operator norm pi/e > 1 (no channel at
     the declared gain); normalised, no CPTP completion has KMS stationary.
  D  for the rescaled instrument c*B, c = (1+Delta^2)^(-1/2) (2026-10-13),
     KMS-stationary completions exist with every population relaxation rate
     t in [0,1]; the rate is not fixed by B.
Exit code non-zero on any failure.
"""
import math
from fractions import Fraction as Fr
from itertools import product

import numpy as np
from scipy.spatial import ConvexHull

# ----------------------------------------------------------------------------
# 0. Frozen constants (as declared 2026-11-07) and rigorous rational bounds
# ----------------------------------------------------------------------------
phi = (1 + math.sqrt(5)) / 2
Delta = 3 / 20 - 80 * math.pi / (1053 * phi)
theta = 2 * math.pi / phi**2
gain = math.pi / math.e
s = Delta ** (1 / 12)

# Rational enclosures: 3.14159 < pi < 3.1416, 2.236 < sqrt5 < 2.2361,
# 2.718 < e < 2.7183 (each certified by an exact integer/rational test).
PI_LO, PI_HI = Fr(314159, 100000), Fr(31416, 10000)
R5_LO, R5_HI = Fr(2236, 1000), Fr(22361, 10000)
E_LO, E_HI = Fr(2718, 1000), Fr(27183, 10000)
assert R5_LO**2 < 5 < R5_HI**2
# e enclosure from the alternating-free series: sum_{k<=10} 1/k! < e <
# sum_{k<=10} 1/k! + 2/11!
partial = sum(Fr(1, math.factorial(k)) for k in range(11))
assert E_LO < partial and partial + Fr(2, math.factorial(11)) < E_HI
# pi enclosure: Machin with exact alternating-series truncation bounds.
def arctan_inv_bounds(n, terms):
    lo = hi = Fr(0)
    acc = Fr(0)
    for k in range(terms):
        acc += Fr((-1) ** k, (2 * k + 1) * n ** (2 * k + 1))
    nxt = Fr(1, (2 * terms + 1) * n ** (2 * terms + 1))
    return (acc - nxt, acc + nxt)
a5 = arctan_inv_bounds(5, 12)
a239 = arctan_inv_bounds(239, 4)
pi_lo = 16 * a5[0] - 4 * a239[1]
pi_hi = 16 * a5[1] - 4 * a239[0]
assert PI_LO < pi_lo and pi_hi < PI_HI
PHI_LO, PHI_HI = (1 + R5_LO) / 2, (1 + R5_HI) / 2
# Delta = 3/20 - 80 pi /(1053 phi): enclose.
D_LO = Fr(3, 20) - 80 * PI_HI / (1053 * PHI_LO)
D_HI = Fr(3, 20) - 80 * PI_LO / (1053 * PHI_HI)
assert 0 < D_LO < D_HI < Fr(1, 100)
assert D_LO <= Fr(Delta) <= D_HI
# theta/pi = 2/phi^2 = 4 - 2 phi lies in (1/6, 5/6)  =>  sin^2 theta > 1/4.
TH_LO, TH_HI = 4 - 2 * PHI_HI, 4 - 2 * PHI_LO
assert Fr(1, 6) < TH_LO < TH_HI < Fr(5, 6)
assert math.sin(theta) ** 2 > 0.25
# pi/e > 1
assert PI_LO / E_HI > 1
print(f"[0] rigorous: 0 < Delta < 1/100 (Delta = {Delta:.15g}); "
      f"sin^2(theta) > 1/4 > Delta^2; pi/e > 1")

# ----------------------------------------------------------------------------
# 1. Native icosahedral face geometry (same cellular code as 2026-11-07)
# ----------------------------------------------------------------------------
ico = np.array([[0, a, b * phi] for a, b in product((-1, 1), repeat=2)]
               + [[a, b * phi, 0] for a, b in product((-1, 1), repeat=2)]
               + [[a * phi, 0, b] for a, b in product((-1, 1), repeat=2)], float)
pts = ico / np.linalg.norm(ico, axis=1)[:, None]
hull = ConvexHull(pts)
groups = {}
for tri, plane in zip(hull.simplices, hull.equations):
    groups.setdefault(tuple(np.round(plane, 8)), set()).update(tri.tolist())
faces = []
for plane, c0 in groups.items():
    cs = list(c0)
    center = pts[cs].mean(axis=0)
    nrm = np.array(plane[:3]); nrm /= np.linalg.norm(nrm)
    e1 = pts[cs[0]] - center; e1 /= np.linalg.norm(e1)
    e2 = np.cross(nrm, e1)
    faces.append(sorted(cs, key=lambda i: math.atan2(
        np.dot(pts[i] - center, e2), np.dot(pts[i] - center, e1))))
edges = sorted({tuple(sorted((f[i], f[(i + 1) % len(f)])))
                for f in faces for i in range(len(f))})
V, E, F = len(pts), len(edges), len(faces)
assert (V, E, F) == (12, 30, 20)
eidx = {e: i for i, e in enumerate(edges)}
b2 = np.zeros((E, F), int)
C = np.zeros((F, V), int)
for j, face in enumerate(faces):
    C[j, face] = 1
    for i in range(3):
        a, b = face[i], face[(i + 1) % 3]
        b2[eidx[tuple(sorted((a, b)))], j] = 1 if a < b else -1
L = b2.T @ b2
normals = C @ pts
normals = normals / np.linalg.norm(normals, axis=1)[:, None]
deg = int(L[0, 0]); adj = deg * np.eye(F, dtype=int) - L
# graph distance on faces (BFS)
dist = np.full((F, F), 99, int)
for i in range(F):
    dist[i, i] = 0; frontier = [i]
    while frontier:
        nxt = []
        for u in frontier:
            for w in np.flatnonzero(adj[u] != 0):
                if dist[i, w] == 99:
                    dist[i, w] = dist[i, u] + 1; nxt.append(w)
        frontier = nxt
K = np.zeros((F, F), int)
for i in range(F):
    for j in range(F):
        if dist[i, j] != 2:
            continue
        for k in np.flatnonzero((adj[i] != 0) & (adj[:, j] != 0)):
            vol = np.linalg.det(np.array([normals[i], normals[k], normals[j]]))
            assert abs(vol) > 1e-6
            K[i, j] += 1 if vol > 0 else -1
assert np.array_equal(K, -K.T)

# ----------------------------------------------------------------------------
# 2. Exact rational projector algebra
# ----------------------------------------------------------------------------
def fmat(A):
    return [[Fr(int(x)) for x in row] for row in A]
def mul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return [[sum(A[i][k] * B[k][j] for k in range(m) if A[i][k]) for j in range(p)]
            for i in range(n)]
def add(A, B, a=1, b=1):
    return [[a * x + b * y for x, y in zip(r, q)] for r, q in zip(A, B)]
def T_(A):
    return [list(r) for r in zip(*A)]
def eye(n):
    return [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
def inv(A):
    n = len(A); M = [row[:] + e for row, e in zip(A, eye(n))]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]; M[c] = [x / pv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]; M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [row[n:] for row in M]
def zero(A):
    return all(x == 0 for r in A for x in r)
def tr(A):
    return sum(A[i][i] for i in range(len(A)))

Cq, Lq, Kq, I20 = fmat(C), fmat(L), fmat(K), eye(20)
P = add(I20, mul(mul(Cq, inv(mul(T_(Cq), Cq))), T_(Cq)), 1, -1)
P3 = [[x / 2 for x in r] for r in mul(P, add(I20, Lq, 5, -1))]
P5 = [[x / 2 for x in r] for r in mul(P, add(Lq, I20, 1, -3))]
assert zero(add(mul(P, P), P, 1, -1))
assert zero(add(mul(P3, P3), P3, 1, -1)) and zero(add(mul(P5, P5), P5, 1, -1))
assert zero(mul(P3, P5)) and zero(add(add(P3, P5), P, 1, -1))
assert (tr(P3), tr(P5)) == (4, 4)
assert P3 == T_(P3) and P5 == T_(P5)
K2 = mul(Kq, Kq)
assert zero(add(K2, P, 1, 15))                    # K^2 = -15 P
assert zero(add(mul(Kq, P3), mul(P5, Kq), 1, -1))  # K P3 = P5 K
assert zero(add(mul(Kq, P5), mul(P3, Kq), 1, -1))  # K P5 = P3 K
assert zero(add(mul(P, Kq), Kq, 1, -1))            # K = P K
ones = [[Fr(1)] for _ in range(20)]
assert zero(mul(T_(ones), P)) and zero(mul(T_(ones), Kq))
print("[1] exact: P3,P5 orthogonal rank-4 projectors, P3+P5=P_hidden, "
      "K^2=-15P, K P3=P5 K, 1^T P = 1^T K = 0")

# ----------------------------------------------------------------------------
# 3. Theorem C (classical reading): zero column sums
# ----------------------------------------------------------------------------
Pf, P3f, P5f = (np.array(X, float) for X in (P, P3, P5))
J = K / math.sqrt(15)
Tm = P3f + Delta**2 * P5f
Bm = P3f + Delta * P5f
U = math.cos(theta) * Pf + math.sin(theta) * J
A0 = gain * U @ (P3f + s * P5f)
for name, M in (("T", Tm), ("B", Bm), ("A0", A0)):
    colsum = np.abs(np.ones(20) @ M).max()
    assert colsum < 1e-12 and np.abs(M).max() > 0.1 and M.min() < -1e-3
    print(f"[C] {name}: max |column sum| = {colsum:.1e} (exactly 0 by 1^T P = 1^T K = 0); "
          f"min entry {M.min():.6f} < 0 -> not (sub)stochastic")

# ----------------------------------------------------------------------------
# hidden 8-dimensional carrier: orthonormal basis of range P
# ----------------------------------------------------------------------------
w, Q = np.linalg.eigh(Pf)
Q = Q[:, w > 0.5]; assert Q.shape[1] == 8
h = lambda M: Q.T @ M @ Q
p3, p5, j8, I8 = h(P3f), h(P5f), h(J), np.eye(8)
rho_kms = h(Tm) / (4 * (1 + Delta**2))
assert abs(np.trace(rho_kms) - 1) < 1e-14

def apply(kraus, rho):
    return sum(k @ rho @ k.conj().T for k in kraus)
def tp_defect(kraus):
    return np.abs(sum(k.conj().T @ k for k in kraus) - I8).max()
def relent(a, b):
    wa, va = np.linalg.eigh(a); wb, vb = np.linalg.eigh(b)
    la = va @ np.diag(np.log(np.clip(wa, 1e-300, None))) @ va.T
    lb = vb @ np.diag(np.log(wb)) @ vb.T
    return float(np.trace(a @ (la - lb)).real)
def pop5(r):
    return float(np.trace(p5 @ r).real)

# deterministic native test state: 4_3/4_5 coherent, internally non-uniform
v = (p3 + 0.5 * j8 @ p3) @ np.linalg.eigh(p3)[1][:, -1]
rho_test = 0.6 * np.outer(v, v) / (v @ v) + 0.4 * I8 / 8
assert abs(np.trace(rho_test) - 1) < 1e-14

# ----------------------------------------------------------------------------
# 4. Theorem A: Kraus operator B at the declared normalisation
# ----------------------------------------------------------------------------
b8 = h(Bm)
assert np.abs(b8.T @ b8 - (p3 + Delta**2 * p5)).max() < 1e-14
assert np.abs(I8 - b8.T @ b8 - (1 - Delta**2) * p5).max() < 1e-14
assert np.abs(b8 @ rho_kms @ b8 - (p3 + Delta**4 * p5) / (4 * (1 + Delta**2))).max() < 1e-15
# single-Kraus: B^T B has eigenvalues {1 (x4), Delta^2 (x4)}, never c*I
ev = np.sort(np.linalg.eigvalsh(b8.T @ b8))
assert np.allclose(ev, [Delta**2] * 4 + [1] * 4, atol=1e-14)
# (a) dephasing completion (2026-10-27 K1): KMS stationary, populations frozen
deph = [b8, math.sqrt(1 - Delta**2) * p5]
assert tp_defect(deph) < 1e-14
assert np.abs(apply(deph, rho_kms) - rho_kms).max() < 1e-15
r = rho_test.copy(); D0 = relent(r, rho_kms); p50 = pop5(r)
for _ in range(400):
    r = apply(deph, r)
binary_floor = (p50 * math.log(p50 / (Delta**2 / (1 + Delta**2)))
                + (1 - p50) * math.log((1 - p50) / (1 / (1 + Delta**2))))
assert abs(pop5(r) - p50) < 1e-13
assert relent(r, rho_kms) >= binary_floor - 1e-9 and binary_floor > 1
print(f"[A] dephasing completion: KMS fixed; p5 conserved {p50:.6f} -> {pop5(r):.6f}; "
      f"D(rho_n||KMS) {D0:.4f} -> {relent(r, rho_kms):.4f} >= binary floor {binary_floor:.4f}")
# (b) native amplitude-damping completion sqrt(1-D^2) J P5 (maps 4_5 -> 4_3)
amp = [b8, math.sqrt(1 - Delta**2) * j8 @ p5]
assert tp_defect(amp) < 1e-14
assert np.abs(apply(amp, rho_kms) - rho_kms).max() > 1e-6
r = rho_kms.copy()
for _ in range(200):
    r = apply(amp, r)
assert pop5(r) < 1e-12
print(f"[A] amplitude-damping completion J P5: KMS NOT stationary "
      f"(p5 -> {pop5(r):.1e}); attractor is supported on 4_3")
# (c) generic check of the theorem: mixture of completions, KMS-stationary
#     iff the 4_3 leak vanishes; population of 4_5 conserved when stationary
for lam in (0.0, 0.25, 0.5, 1.0):
    kr = [b8, math.sqrt((1 - lam) * (1 - Delta**2)) * p5,
          math.sqrt(lam * (1 - Delta**2)) * j8 @ p5]
    assert tp_defect(kr) < 1e-14
    stat = np.abs(apply(kr, rho_kms) - rho_kms).max() < 1e-15
    assert stat == (lam == 0.0)
print("[A] completion family {B, sqrt((1-l)(1-D^2))P5, sqrt(l(1-D^2))J P5}: "
      "KMS stationary exactly at l = 0 (the population-conserving member)")

# ----------------------------------------------------------------------------
# 5. Theorem B: rotating 24-clock transfer A0
# ----------------------------------------------------------------------------
a8 = h(A0)
assert np.abs(a8.T @ a8 - gain**2 * (p3 + s**2 * p5)).max() < 1e-12
assert abs(np.linalg.norm(a8, 2) - gain) < 1e-12 and gain > 1
m8 = a8 / gain
out = m8 @ rho_kms @ m8.T
lower = pop5(out)
assert lower >= (math.sin(theta)**2) / (1 + Delta**2) - 1e-12
assert lower - Delta**2 / (1 + Delta**2) > 0.2
print(f"[B] ||A0|| = pi/e = {gain:.12f} > 1: no channel at declared gain; "
      f"normalised: p5 of M rho_KMS M^T = {lower:.6f} > KMS p5 = "
      f"{Delta**2/(1+Delta**2):.3e}, so no completion keeps KMS")

# ----------------------------------------------------------------------------
# 6. Theorem D: rescaled instrument c B (2026-10-13), rate non-uniqueness
# ----------------------------------------------------------------------------
c = 1 / math.sqrt(1 + Delta**2)
k0 = c * b8
kswap = c * (j8 @ p5 + Delta * j8 @ p3)
kdeph = c * (Delta * p3 + p5)              # 2026-10-13 B_minus
qk = Delta**2 / (1 + Delta**2)
for t in (0.0, 0.5, 1.0):
    kr = [k0, math.sqrt(t) * kswap, math.sqrt(1 - t) * kdeph]
    assert tp_defect(kr) < 1e-14
    assert np.abs(apply(kr, rho_kms) - rho_kms).max() < 1e-15
    r = rho_test.copy(); p_in = pop5(r); r1 = apply(kr, r)
    assert abs(pop5(r1) - ((1 - t) * p_in + t * qk)) < 1e-13
print("[D] c = (1+D^2)^(-1/2): completions {cB, sqrt(t) c(J P5 + D J P3), "
      "sqrt(1-t) c(D P3 + P5)} are CPTP, KMS-stationary, with p5 relaxation "
      "rate t for every t in [0,1]; t = 0 is the archived 2026-10-13 instrument")

# ----------------------------------------------------------------------------
# 7. Corollary E: every archived declared channel is unital
# ----------------------------------------------------------------------------
declared = {
    "2026-10-27 dephasing {B, sqrt(1-D^2)P5}": deph,
    "2026-10-13 instrument {cB, c(D P3+P5)}": [k0, kdeph],
    "24-clock rotation Ad(U_theta)": [h(U)],
}
assert np.abs(h(U).T @ h(U) - I8).max() < 1e-14
for name, kr in declared.items():
    assert tp_defect(kr) < 1e-14
    assert np.abs(apply(kr, I8 / 8) - I8 / 8).max() < 1e-15
mixed = lambda r: apply(declared["2026-10-13 instrument {cB, c(D P3+P5)}"],
                        apply(declared["24-clock rotation Ad(U_theta)"], r))
r = rho_kms.copy()
for _ in range(300):
    r = mixed(r)
assert np.abs(r - I8 / 8).max() < 1e-6
assert np.linalg.norm(rho_kms - I8 / 8, 2) > 0.12
print("[E] all three declared channels are unital (fix P/8 != KMS); e.g. "
      "instrument o rotation drives KMS itself to P/8 "
      f"(max dev {np.abs(r - I8/8).max():.1e})")

print("ALL CHECKS PASSED: OBSTRUCTION (A, B, C, E) + NON-UNIQUENESS (D)")
