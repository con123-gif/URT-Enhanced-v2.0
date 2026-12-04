#!/usr/bin/env python3
"""P1.3a (lane s1): the R-even, range-<=1 neutral (1,1) join on v61 is the five-coefficient Wilson family
    X(c) = m*MASS + ks*K_s + rs*W_s + kt*K_t + rt*W_t        (D-language;  h(c) = (1 x g5) X(c))
(P1.2a + P1.2b).  Here it is classified at flat links (and every pure-gauge link field) by the spectral data that
MAP_SPEC C13 needs: the sea gap, the closed-form spectrum, and the pole structure of the propagating sector.

Part A  the five pieces at flat links, built from the archived v61 lattice (Newton_Cathedral_Full_v61.py imported, not
        copied; R_EXACT, M_EXACT unmodified), as exact Gaussian-integer matrices (scaled by 16).  The archived point
        c0 = (3R+1-M, 1, R, 1, 1) reproduces (1 x g5)(D_W - M) of v61.wilson_operator_from_links (float).  Exact operator
        identities:  K_s(0) = 0;  W_s(0) = -sum_k S_k (x) 1;  K_t(0) = (P8/16)(T - T^t) (x) g0;  W_t(0) = -(P8/16)(T + T^t) (x) 1,
        with S_k the spatial shifts, T the antiperiodic time shift, P8 = sum_s S^s = 8 P0 (P0 = spatially uniform projector).
Part B  spectrum.  Closed form vs eigvalsh at deterministic coefficient points; exact determinant formula
        det X(c) = mu1^72 mu2^72 mu3^24 ((a^2 + kt^2/4 + 3rt^2/4)^2 - 3a^2 rt^2)^4 (a^2 + kt^2)^4, a = m - 3rs, mu_j = a + 2j rs,
        checked with python-flint (det of the 384 x 384 integer real form = (16D)^384 (det X)^2), including a wall point.
Part C  pole structure of the propagating p = 0 sector.  On g0 = sigma the sector is the 6 x 6 ring operator
        X_sigma = a - alpha T6 - beta T6^-1, alpha = (rt - sigma kt)/2, beta = (rt + sigma kt)/2 (extracted exactly from the
        192 x 192 operator).  Symbolic (sympy): the propagator g(t) = X_sigma^-1[t, 0] has Hankel determinants
        g(t)g(t+2) - g(t+1)^2 = -alpha^(4-t) beta^t / det X_sigma (t = 1, 2, 3): one exponential iff alpha*beta = 0 iff rt^2 = kt^2.
Part D  consequences for the join: kappa_s is invisible at flat links (exact) but visible at non-flat links (float);
        pure-gauge invariance of the spectrum (float); archived-point data (pole energy as an arb interval).

Exits non-zero on any failure. numpy + sympy + python-flint. No fitted or measured inputs; no random matrices.
"""
from __future__ import annotations

import importlib.util
import itertools
import math
import sys
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np
import sympy as sp
import flint

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
SRC = REPO / "research_archive/2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py"
spec = importlib.util.spec_from_file_location("v61_s1_p13a", SRC)
v61 = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = v61
spec.loader.exec_module(v61)

N_OK = 0


def ok(cond, msg):
    global N_OK
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)
    N_OK += 1
    print("ok  :", msg)


# ----------------------------------------------------------------------------- Part A
print("== Part A: the five Wilson pieces at flat links, exact (Gaussian integers, scaled by 16) ==")
gam_np, g5_np = v61.gamma_matrices()


def gint(mat):
    re, im = np.rint(mat.real).astype(np.int64), np.rint(mat.imag).astype(np.int64)
    if np.abs(mat - (re + 1j * im)).max() != 0:
        raise SystemExit("FAIL: gamma matrix entries are not Gaussian integers")
    return re, im


GAM = [gint(g) for g in gam_np]
G5 = gint(g5_np)
I4 = (np.eye(4, dtype=np.int64), np.zeros((4, 4), np.int64))
R, M = Fr(v61.R_EXACT), Fr(v61.M_EXACT)
SITES, DIRS, IDX = v61.SITES, v61.DIRECTIONS, v61.SITE_INDEX
ns, nd = len(SITES), len(DIRS)
NL, NN = ns * nd, 4 * ns
ok((ns, nd, NL, v61.NT, v61.NS) == (48, 11, 528, 6, 2), "archived lattice: 48 sites = 6 slices x 2^3, 3 spatial + 8 temporal directions, 528 links")
ok(all(d[0] == 1 for d in DIRS[3:]) and all(d[0] == 0 for d in DIRS[:3]), "directions 0-2 spatial, 3-10 temporal (t -> t+1 with spatial offset)")

# fwd / bwd 4x4 blocks of each piece, times 16:  (re, im, integer factor)
PIECES = ("MASS", "K_s", "W_s", "K_t", "W_t")


def piece_blocks(name, d):
    """(fwd, bwd) Gaussian-integer 4x4 blocks of 16 * piece on direction d (None if the piece has no hop there)."""
    sp_dir = d < 3
    if name == "K_s" and sp_dir:
        g = GAM[d + 1]
        return (8 * g[0], 8 * g[1]), (-8 * g[0], -8 * g[1])
    if name == "W_s" and sp_dir:
        return (-8 * I4[0], 0 * I4[1]), (-8 * I4[0], 0 * I4[1])
    if name == "K_t" and not sp_dir:
        g = GAM[0]
        return (g[0], g[1]), (-g[0], -g[1])
    if name == "W_t" and not sp_dir:
        return (-I4[0], 0 * I4[1]), (-I4[0], 0 * I4[1])
    return None


def build_exact(name):
    re, im = np.zeros((NN, NN), np.int64), np.zeros((NN, NN), np.int64)
    if name == "MASS":
        return 16 * np.eye(NN, dtype=np.int64), im
    for d, disp in enumerate(DIRS):
        blocks = piece_blocks(name, d)
        if blocks is None:
            continue
        (fr, fi), (br, bi) = blocks
        rev = tuple(-v for v in disp)
        for x, site in enumerate(SITES):
            y, z = IDX[v61.periodic_shift(site, disp)], IDX[v61.periodic_shift(site, rev)]
            s1, s2 = v61.antiperiodic_sign(site, disp), v61.antiperiodic_sign(site, rev)
            re[4 * x:4 * x + 4, 4 * y:4 * y + 4] += s1 * fr
            im[4 * x:4 * x + 4, 4 * y:4 * y + 4] += s1 * fi
            re[4 * x:4 * x + 4, 4 * z:4 * z + 4] += s2 * br
            im[4 * x:4 * x + 4, 4 * z:4 * z + 4] += s2 * bi
    return re, im


def build_float(name, theta):
    """16 * piece at link phases theta (forward term of link (x,d) carries e^{i theta}, its backward term e^{-i theta})."""
    out = np.zeros((NN, NN), complex)
    if name == "MASS":
        return 16 * np.eye(NN, dtype=complex)
    for d, disp in enumerate(DIRS):
        blocks = piece_blocks(name, d)
        if blocks is None:
            continue
        (fr, fi), (br, bi) = blocks
        F, B = fr + 1j * fi, br + 1j * bi
        rev = tuple(-v for v in disp)
        for x, site in enumerate(SITES):
            y, z = IDX[v61.periodic_shift(site, disp)], IDX[v61.periodic_shift(site, rev)]
            s1, s2 = v61.antiperiodic_sign(site, disp), v61.antiperiodic_sign(site, rev)
            out[4 * x:4 * x + 4, 4 * y:4 * y + 4] += s1 * F * np.exp(1j * theta[x * nd + d])
            out[4 * x:4 * x + 4, 4 * z:4 * z + 4] += s2 * B * np.exp(-1j * theta[z * nd + d])
    return out


EX = {nm: build_exact(nm) for nm in PIECES}
theta0 = np.zeros(NL)
theta_det = np.array([((l + 1) * 3) % 17 / 7.0 for l in range(NL)])      # deterministic non-flat links (Q53 / P1.2a / P1.2b)
for nm in PIECES:
    re, im = EX[nm]
    ok(np.array_equal(build_float(nm, theta0), re + 1j * im), f"{nm}: float builder at flat links == exact Gaussian-integer piece")

c0 = (3 * R + 1 - M, Fr(1), R, Fr(1), Fr(1))           # archived point (m, ks, rs, kt, rt)
GAMMA5 = np.kron(np.eye(ns), g5_np)


def X_float(c, theta):
    return sum(float(cv) * build_float(nm, theta) for cv, nm in zip(c, PIECES)) / 16.0


for lbl, th in (("flat", theta0), ("deterministic non-flat", theta_det)):
    arch = v61.wilson_operator_from_links(np.exp(1j * th.reshape(ns, nd))) - float(M) * np.eye(NN)
    err = np.abs(X_float(c0, th) - arch).max()
    ok(err < 1e-13, f"archived point c0 = (3R+1-M, 1, R, 1, 1) reproduces v61 D_W - M at {lbl} links (max diff {err:.1e})")

# exact structural operators on the 48 sites
S = []
for k in range(3):
    e = tuple(1 if j == k + 1 else 0 for j in range(4))
    Sk = np.zeros((ns, ns), np.int64)
    for x, site in enumerate(SITES):
        Sk[x, IDX[v61.periodic_shift(site, e)]] = 1
    S.append(Sk)
T = np.zeros((ns, ns), np.int64)
for x, site in enumerate(SITES):
    T[x, IDX[v61.periodic_shift(site, (1, 0, 0, 0))]] = v61.antiperiodic_sign(site, (1, 0, 0, 0))
E48 = np.eye(ns, dtype=np.int64)
ok(all(np.array_equal(Sk @ Sk, E48) for Sk in S) and all(np.array_equal(S[i] @ S[j], S[j] @ S[i]) for i in range(3) for j in range(3)),
   "spatial shifts S_k: involutions (N_s = 2, so +e_k = -e_k) and mutually commuting")
ok(np.array_equal(T @ T.T, E48) and np.array_equal(np.linalg.matrix_power(T, 6), -E48) and all(np.array_equal(T @ Sk, Sk @ T) for Sk in S),
   "time shift T: signed permutation, T^6 = -1 (antiperiodic), commutes with every S_k")
P8 = sum(np.linalg.matrix_power(S[0], a) @ np.linalg.matrix_power(S[1], b) @ np.linalg.matrix_power(S[2], cc)
         for a, b, cc in itertools.product((0, 1), repeat=3))
ok(np.array_equal(P8 @ P8, 8 * P8) and np.trace(P8) == 48 and all(np.array_equal(P8 @ Sk, P8) for Sk in S),
   "P8 = sum_s S^s = 8 P0 with P0 the projector onto spatially uniform functions (rank 6: one per time slice)")


def kron2(A, B):                       # integer A (48x48) (x) Gaussian-integer B (4x4) -> (re, im)
    return np.kron(A, B[0]), np.kron(A, B[1])


def eq(P, Q):
    return np.array_equal(P[0], Q[0]) and np.array_equal(P[1], Q[1])


ok(eq(EX["K_s"], (0 * EX["K_s"][0], 0 * EX["K_s"][1])),
   "K_s(theta = 0) = 0 exactly: on the N_s = 2 lattice the forward and backward spatial kinetic hops land on the same site pair and cancel")
ok(eq(EX["W_s"], kron2(-16 * (S[0] + S[1] + S[2]), I4)), "W_s(0) = -sum_k S_k (x) 1  (exact)")
ok(eq(EX["K_t"], kron2(P8 @ (T - T.T), GAM[0])), "K_t(0) = (P8/16)(T - T^-1) (x) g0 = P0 (T - T^-1)/2 (x) g0  (exact)")
ok(eq(EX["W_t"], kron2(-P8 @ (T + T.T), I4)), "W_t(0) = -(P8/16)(T + T^-1) (x) 1 = -P0 (T + T^-1)/2 (x) 1  (exact)")
ok(np.array_equal((8 * E48 - P8) @ P8, 0 * P8) and np.array_equal(EX["K_t"][0] @ np.kron(8 * E48 - P8, np.eye(4, dtype=np.int64)), 0 * EX["K_t"][0])
   and np.array_equal(EX["W_t"][0] @ np.kron(8 * E48 - P8, np.eye(4, dtype=np.int64)), 0 * EX["W_t"][0]),
   "temporal pieces annihilate the 7 spatial momenta p != 0 (range of 1 - P0): every p != 0 sector is STATIC (no temporal hop) at flat links")

# ----------------------------------------------------------------------------- Part B
print("== Part B: closed-form spectrum and exact determinant ==")
P0S = [(2 * n + 1) * math.pi / 6 for n in range(6)]          # antiperiodic Matsubara momenta


def closed_spectrum(c):
    m, ks, rs, kt, rt = (float(v) for v in c)
    a = m - 3 * rs
    ev = []
    for j, mult in ((1, 3), (2, 3), (3, 1)):
        mu = a + 2 * j * rs
        ev += [mu, -mu] * (2 * 6 * mult)
    for p0 in P0S:
        w = math.sqrt((a - rt * math.cos(p0)) ** 2 + (kt * math.sin(p0)) ** 2)
        ev += [w, w, -w, -w]
    return np.sort(np.array(ev))


POINTS = [
    ("archived c0", c0),
    ("A", (Fr(1, 2), Fr(3, 2), Fr(1, 3), Fr(2), Fr(1))),
    ("B", (Fr(2), Fr(0), Fr(1), Fr(1), Fr(3, 2))),
    ("C", (Fr(-1, 3), Fr(1), Fr(1, 2), Fr(-1), Fr(1))),
    ("D", (Fr(5, 4), Fr(2), Fr(1, 4), Fr(1, 2), Fr(1, 2))),
    ("E", (Fr(7, 3), Fr(1, 2), Fr(2, 3), Fr(3), Fr(-2))),
]
for lbl, c in POINTS:
    for th_lbl, th in (("flat", theta0), ("pure gauge", None)):
        if th is None:
            lam = np.array([((x + 2) * 5) % 11 / 3.0 for x in range(ns)])          # deterministic site phases
            th = np.array([lam[l // nd] - lam[IDX[v61.periodic_shift(SITES[l // nd], DIRS[l % nd])]] for l in range(NL)])
        hn = GAMMA5 @ X_float(c, th)
        ok(np.abs(hn - hn.conj().T).max() < 1e-13, f"point {lbl}, {th_lbl} links: h(c) Hermitian")
        evs = np.linalg.eigvalsh(hn)
        err = np.abs(evs - closed_spectrum(c)).max()
        ok(err < 1e-11 and np.abs(evs).min() > 1e-6 and int((evs < 0).sum()) == 96,
           f"point {lbl}, {th_lbl} links: spectrum of h(c) == closed form (max diff {err:.1e}); gapped (min |ev| {np.abs(evs).min():.3f}); 96/96 sea")


def det_formula(c):
    m, ks, rs, kt, rt = c
    a = m - 3 * rs
    mu = [a + 2 * j * rs for j in (1, 2, 3)]
    u = a * a + kt * kt / 4 + 3 * rt * rt / 4
    return mu[0] ** 72 * mu[1] ** 72 * mu[2] ** 24 * (u * u - 3 * a * a * rt * rt) ** 4 * (a * a + kt * kt) ** 4


def det_exact_sq(c):
    """(det X(c))^2 from the exact 384 x 384 integer real form of D * 16 * X(c)."""
    D = 1
    for v in c:
        D = D * v.denominator // math.gcd(D, v.denominator)
    re = sum(int(v * D) * EX[nm][0] for v, nm in zip(c, PIECES))
    im = sum(int(v * D) * EX[nm][1] for v, nm in zip(c, PIECES))
    big = np.block([[re, -im], [im, re]])
    dt = flint.fmpz_mat(big.tolist()).det()
    return Fr(int(dt), (16 * D) ** 384)


DET_POINTS = [("A", POINTS[1][1]), ("D", POINTS[4][1]), ("archived c0", c0),
              ("wall: kt = 0, a = 0", (Fr(3, 2), Fr(1), Fr(1, 2), Fr(0), Fr(1))),
              ("wall: mu_2 = 0", (Fr(1), Fr(1), Fr(1), Fr(1), Fr(1)))]
for lbl, c in DET_POINTS:
    lhs, rhs = det_exact_sq(c), det_formula(c) ** 2
    ok(lhs == rhs, f"exact determinant at point {lbl}: (det X)^2 from flint == formula^2 (det X = {'0' if rhs == 0 else 'nonzero'})")

# ----------------------------------------------------------------------------- Part C
print("== Part C: pole structure of the propagating p = 0 sector ==")
# exact extraction: basis U_t = sum_{x in slice t} e_x (x) v_sigma, v_sigma = (1, 0, sigma, 0) (g0 v = sigma v)
ok(np.array_equal(GAM[0][0] @ np.array([1, 0, 1, 0]), np.array([1, 0, 1, 0])) and np.array_equal(GAM[0][0] @ np.array([1, 0, -1, 0]), -np.array([1, 0, -1, 0]))
   and not GAM[0][1].any(), "g0 eigenvectors v_+ = (1,0,1,0), v_- = (1,0,-1,0)")
T6 = sp.zeros(6, 6)
for t in range(6):
    T6[t, (t + 1) % 6] = -1 if t == 5 else 1
SLICE = [[x for x, s in enumerate(SITES) if s[0] == t] for t in range(6)]


def sector_matrix(c, sigma):
    """exact 6x6 matrix of X(c) on span{U_t (x) v_sigma}, plus an exact invariance check."""
    v = np.array([1, 0, sigma, 0], dtype=object)
    U = []
    for t in range(6):
        vec = np.zeros(NN, dtype=object)
        for x in SLICE[t]:
            vec[4 * x:4 * x + 4] = v
        U.append(vec)
    Xre = sum(np.array(EX[nm][0], dtype=object) * cv for cv, nm in zip(c, PIECES))
    Xim = sum(np.array(EX[nm][1], dtype=object) * cv for cv, nm in zip(c, PIECES))
    Msig = sp.zeros(6, 6)
    for t in range(6):
        col_re, col_im = Xre.dot(U[t]), Xim.dot(U[t])
        recon = np.zeros(NN, dtype=object)
        for tp in range(6):
            e_re, e_im = U[tp].dot(col_re), U[tp].dot(col_im)
            if e_im != 0:
                return None
            val = Fr(e_re) / 256                      # |U|^2 = 16, and X = X16 / 16
            Msig[tp, t] = sp.Rational(val.numerator, val.denominator)
            recon = recon + U[tp] * val * 16
        if any(col_re[i] != recon[i] for i in range(NN)) or any(col_im[i] != 0 for i in range(NN)):
            return None
    return Msig


for lbl, c in POINTS[:4]:
    m, ks, rs, kt, rt = (sp.Rational(v.numerator, v.denominator) for v in c)
    for sigma in (1, -1):
        Ms = sector_matrix(c, sigma)
        ok(Ms is not None, f"point {lbl}, sigma = {sigma:+d}: span{{U_t (x) v_sigma}} is X(c)-invariant and X(c) is real on it (exact)")
        al, be = (rt - sigma * kt) / 2, (rt + sigma * kt) / 2
        ok(Ms == (m - 3 * rs) * sp.eye(6) - al * T6 - be * T6.T,
           f"point {lbl}, sigma = {sigma:+d}: X_sigma = a - alpha T6 - beta T6^-1 with a = m - 3rs, alpha = (rt - sigma kt)/2, beta = (rt + sigma kt)/2")

a_, al_, be_ = sp.symbols("a alpha beta")
Xs = a_ * sp.eye(6) - al_ * T6 - be_ * T6.T
dets = sp.factor(Xs.det())
ok(sp.expand(dets - (a_ ** 2 + (al_ - be_) ** 2) * (a_ ** 4 - a_ ** 2 * (al_ ** 2 + 4 * al_ * be_ + be_ ** 2) + (al_ ** 2 + al_ * be_ + be_ ** 2) ** 2)) == 0,
   "det X_sigma = (a^2 + (alpha-beta)^2)(a^4 - a^2(alpha^2 + 4 alpha beta + beta^2) + (alpha^2 + alpha beta + beta^2)^2)  (symbolic)")
adj = Xs.adjugate()
g = [sp.cancel(adj[t, 0] / dets) for t in range(6)]
for t in (1, 2, 3):
    Ht = sp.cancel(g[t] * g[t + 2] - g[t + 1] ** 2)
    ok(sp.cancel(Ht + al_ ** (4 - t) * be_ ** t / dets) == 0,
       f"Hankel determinant g({t})g({t + 2}) - g({t + 1})^2 = -alpha^{4 - t} beta^{t} / det X_sigma  (symbolic, every a, alpha, beta with det != 0)")
for gb, lbl in ((be_, "beta = 0"), (al_, "alpha = 0")):
    gg = [sp.factor(sp.cancel(gi.subs(gb, 0))) for gi in g]
    ratio = sp.cancel(gg[2] / gg[1])
    ok(all(sp.cancel(gg[t + 1] - ratio * gg[t]) == 0 for t in range(1, 5)) and all(gi != 0 for gi in gg[1:]),
       f"{lbl}: g(1..5) is ONE geometric sequence, ratio {ratio}, every term non-zero (single simple pole, non-zero residue)")
# numeric cross-check of the criterion at the rational points (exact)
for lbl, c in POINTS:
    m, ks, rs, kt, rt = (sp.Rational(v.numerator, v.denominator) for v in c)
    for sigma in (1, -1):
        al, be = (rt - sigma * kt) / 2, (rt + sigma * kt) / 2
        G = ((m - 3 * rs) * sp.eye(6) - al * T6 - be * T6.T).inv()
        H = [G[t, 0] * G[t + 2, 0] - G[t + 1, 0] ** 2 for t in (1, 2, 3)]
        single = all(h_ == 0 for h_ in H)
        ok(single == (rt ** 2 == kt ** 2), f"point {lbl}, sigma = {sigma:+d}: single exponential = {single}, rt^2 = kt^2 is {rt ** 2 == kt ** 2}")

# ----------------------------------------------------------------------------- Part D
print("== Part D: consequences and archived-point data ==")
Ks_det = build_float("K_s", theta_det) / 16
ok(np.abs(Ks_det).max() > 0.1, f"K_s(theta) != 0 at the deterministic non-flat links (max entry {np.abs(Ks_det).max():.3f})")
c_shift = (c0[0], Fr(3, 2), c0[2], c0[3], c0[4])
e1 = np.linalg.eigvalsh(GAMMA5 @ X_float(c0, theta_det))
e2 = np.linalg.eigvalsh(GAMMA5 @ X_float(c_shift, theta_det))
ok(np.abs(e1 - e2).max() > 1e-3, f"kappa_s 1 -> 3/2 moves the spectrum at non-flat links (max shift {np.abs(e1 - e2).max():.3f}): kappa_s is visible off flat links")
e3 = np.linalg.eigvalsh(GAMMA5 @ X_float(c0, theta0))
e4 = np.linalg.eigvalsh(GAMMA5 @ X_float(c_shift, theta0))
ok(np.abs(e3 - e4).max() < 1e-13, "kappa_s 1 -> 3/2 leaves the flat-link spectrum unchanged (consistent with K_s(0) = 0 exactly)")
a0 = 1 - M
mus = [a0 + 2 * j * R for j in (1, 2, 3)]
ok(a0 > 0 and all(mu > 0 for mu in mus) and det_formula(c0) > 0,
   f"archived point: a0 = 1 - M = {a0} > 0, mu_j = 1 - M + 2jR > 0 (j = 1, 2, 3), det X(c0) > 0 (exact)")
ok(c0[3] ** 2 == c0[4] ** 2, "archived point: rt = kt = 1, so the propagating sector has a single simple pole per g0-eigenvalue")
E0 = -(flint.arb(flint.fmpq(a0.numerator, a0.denominator)).log())
ok(E0 > 1.565 and E0 < 1.566, f"archived pole energy E0 = -ln(1 - M) = {E0.str(15)} (arb interval; lattice units)")

# ----------------------------------------------------------------------------- Part E
print("== Part E: the archived chamber and the R-even join (every source) ==")


def in_chamber(c):
    """archived chamber C0: rt = kt > 0, 0 < a < rt, mu_j > 0 (j = 1, 2, 3)   (closed form certified in Parts B, C)."""
    m, ks, rs, kt, rt = c
    a = m - 3 * rs
    return rt == kt and rt > 0 and 0 < a < rt and all(a + 2 * j * rs > 0 for j in (1, 2, 3))


ok(in_chamber(c0), "archived point c0 lies in the chamber C0 = {rt = kt > 0, 0 < a < rt, mu_1, mu_2, mu_3 > 0}")


def cone(d):
    """d = (dm, dks, drs, dkt, drt) for ONE source invariant s >= 0."""
    dm, dks, drs, dkt, drt = d
    da = dm - 3 * drs
    return dkt == drt and da >= 0 and drt - da >= 0 and da + 2 * drs >= 0 and da + 6 * drs >= 0


def join(c, d3, d5, s3, s5):
    return tuple(c[i] + s3 * d3[i] + s5 * d5[i] for i in range(5))


GRID = [Fr(0), Fr(1, 7), Fr(1), Fr(5), Fr(10 ** 6)]
D_IN = [(Fr(1), Fr(-2), Fr(0), Fr(2), Fr(2)), (Fr(3), Fr(0), Fr(1), Fr(1, 2), Fr(1, 2)), (Fr(0), Fr(7), Fr(0), Fr(0), Fr(0)),
        (Fr(1, 2), Fr(0), Fr(-1, 6), Fr(1), Fr(1))]          # boundary: da = drt = 1, da + 6 drs = 0
D_OUT = [(Fr(0), Fr(0), Fr(0), Fr(1), Fr(0)),          # dkt != drt: second pole
         (Fr(-1), Fr(0), Fr(0), Fr(0), Fr(0)),         # da < 0: a reaches 0
         (Fr(2), Fr(0), Fr(0), Fr(1), Fr(1)),          # da > drt: a reaches rt (massless, then orientation flips)
         (Fr(0), Fr(0), Fr(-1), Fr(0), Fr(0)),         # da = 3 > drt = 0: a reaches rt
         (Fr(-3, 2), Fr(0), Fr(-1), Fr(0), Fr(0))]     # da = 3/2 > drt and da + 2 drs = -1/2 < 0
for d3 in D_IN:
    for d5 in D_IN:
        ok(cone(d3) and cone(d5) and all(in_chamber(join(c0, d3, d5, s3, s5)) for s3 in GRID for s5 in GRID),
           f"cone directions d3 = {tuple(map(str, d3))}, d5 = {tuple(map(str, d5))}: join stays in C0 on the whole (s3, s5) grid up to 10^6")
for d in D_OUT:
    if cone(d):
        continue
    bad = [s for s in GRID if not in_chamber(join(c0, d, (Fr(0),) * 5, s, Fr(0)))]
    ok(len(bad) > 0, f"non-cone direction {tuple(map(str, d))}: join leaves C0 at s3 = {bad[0]} (first grid point)")

print(f"\nP1.3a certificate: {N_OK} checks passed.")
