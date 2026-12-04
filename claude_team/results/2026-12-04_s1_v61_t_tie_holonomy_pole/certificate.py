#!/usr/bin/env python3
"""P1.3b (lane s1): the TIME-REVERSAL-TIED (s0) range-<=1 neutral (1,1) join on v61 at flat links.

Class (P1.2a on-site + P1.2b link rows, chi = s0, under G1; cited, CI-certified there):
    X = X(c) + sum_beta t_beta(y) [e0 ON + e1 SI + e2 SG + e3 TA + e4 TB]_beta          (D-language, h = (1 x g5) X)
with X(c) = m + ks K_s + rs W_s + kt K_t + rt W_t (P1.3a) and the five s0 pieces
    ON  on-site i g0;   SI  spatial Gam = i g0 / 2;   SG  spatial Gam = g0 g_k / 2;
    TA  temporal Gam = s_l i / 16;   TB  temporal Gam = s_l i g0 / 16      (backward block g5 Gam^dag g5).
At a fixed source the T-tied coefficients are real numbers (eon, esi, esg, eta, etb) = sum_beta t_beta e_beta.

Part A  the ten pieces as exact Gaussian-integer matrices (x16) from the archived lattice (v61 imported, unmodified).
        Hermiticity of g5*piece.  Exact flat-link forms:  SG(0) = 0;  SI(0) = i sum_k S_k (x) g0;
        TA(0) = P0 (T - T^-1)/2 (x) i;  TB(0) = P0 (T + T^-1)/2 (x) i g0;  temporal T-tie pieces annihilate p != 0.
        Holonomy identity (exact, every link field): d/dphi K_t(uniform temporal phase phi) = TB, d/dphi W_t = -TA.
Part B  closed-form spectrum (float, flat + pure-gauge links) and exact determinant (python-flint, 384 x 384):
        det X = prod_j (mu_j^2 + e_j^2)^(12 C(3,j)) * |D6(a'_+, alpha'_+, beta'_+)|^4.
Part C  p = 0 ring operator X_sigma = a'_sigma - alpha'_sigma T6 - beta'_sigma T6^-1 (exact, complex); Hankel test over C
        (symbolic); exact single-pole tests at Gaussian-rational points.
Part D  C13 on an open source set  <=>  dkt = drt (R-even) and e3 = -e4 (every T-tied invariant): the temporal T-tie
        deformation is forced onto the uniform U(1)-holonomy direction TB - TA.
Part E  after C13: propagator g(t) = a'^(5-t) beta'^t / (a'^6 + beta'^6), one complex exponential; the p = 0 spectrum is
        the archived one with (a, rt) -> (|a'|, |beta'|) and p0 -> p0 + theta (an imaginary chemical potential);
        E is even and theta odd in the tied source.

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
spec = importlib.util.spec_from_file_location("v61_s1_p13b", SRC)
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
print("== Part A: the ten pieces (5 chi = 1, 5 T-tied), exact Gaussian integers scaled by 16 ==")
gam_np, g5_np = v61.gamma_matrices()


def gint(mat):
    re, im = np.rint(mat.real).astype(np.int64), np.rint(mat.imag).astype(np.int64)
    if np.abs(mat - (re + 1j * im)).max() != 0:
        raise SystemExit("FAIL: gamma matrix entries are not Gaussian integers")
    return re, im


def cmul(A, B):
    return A[0] @ B[0] - A[1] @ B[1], A[0] @ B[1] + A[1] @ B[0]


def cdag(A):
    return A[0].T.copy(), -A[1].T


def cscale(A, z):                     # z = (re, im) Gaussian integer
    return z[0] * A[0] - z[1] * A[1], z[0] * A[1] + z[1] * A[0]


def ceq(A, B):
    return np.array_equal(A[0], B[0]) and np.array_equal(A[1], B[1])


GAM = [gint(g) for g in gam_np]
G5 = gint(g5_np)
I4 = (np.eye(4, dtype=np.int64), np.zeros((4, 4), np.int64))
Z4 = (np.zeros((4, 4), np.int64), np.zeros((4, 4), np.int64))
ok(all(ceq(cmul(GAM[m], GAM[n]) if m == n else (cmul(GAM[m], GAM[n])[0] + cmul(GAM[n], GAM[m])[0],
                                                  cmul(GAM[m], GAM[n])[1] + cmul(GAM[n], GAM[m])[1]),
           I4 if m == n else Z4) for m in range(4) for n in range(4))
   and all(ceq(cmul(G5, GAM[m]), cscale(cmul(GAM[m], G5), (-1, 0))) for m in range(4)) and ceq(cmul(G5, G5), I4)
   and all(ceq(cdag(g), g) for g in GAM + [G5]),
   "archived gammas: Hermitian, {g_mu, g_nu} = 2 delta, g5 anticommutes with every g_mu, g5^2 = 1")
R, M = Fr(v61.R_EXACT), Fr(v61.M_EXACT)
SITES, DIRS, IDX = v61.SITES, v61.DIRECTIONS, v61.SITE_INDEX
ns, nd = len(SITES), len(DIRS)
NL, NN = ns * nd, 4 * ns
ok((ns, nd, NL, v61.NT, v61.NS) == (48, 11, 528, 6, 2), "archived lattice: 48 sites = 6 slices x 2^3, 3 spatial + 8 temporal directions, 528 links")
ok(all(d[0] == 1 for d in DIRS[3:]) and all(d[0] == 0 for d in DIRS[:3]), "directions 0-2 spatial, 3-10 temporal (t -> t+1 with spatial offset)")

CHI1 = ("MASS", "K_s", "W_s", "K_t", "W_t")
TTIE = ("ON", "SI", "SG", "TA", "TB")
PIECES = CHI1 + TTIE
iI = (0, 1)


def fwd16(name, d):
    """forward 4x4 block of 16 * piece on direction d (Gaussian integers), or None."""
    sp_dir = d < 3
    k = d + 1
    table = {
        ("K_s", True): cscale(GAM[k], (8, 0)) if sp_dir else None,
        ("W_s", True): cscale(I4, (-8, 0)),
        ("K_t", False): GAM[0],
        ("W_t", False): cscale(I4, (-1, 0)),
        ("SI", True): cscale(GAM[0], (0, 8)),
        ("SG", True): cscale(cmul(GAM[0], GAM[k]), (8, 0)) if sp_dir else None,
        ("TA", False): cscale(I4, iI),
        ("TB", False): cscale(GAM[0], iI),
    }
    return table.get((name, sp_dir))


def bwd_of(F):
    return cmul(cmul(G5, cdag(F)), G5)


# the generic backward rule g5 Gam^dag g5 reproduces the P1.3a chi = 1 blocks exactly
P13A_BWD = {"K_s": lambda k: cscale(GAM[k], (-8, 0)), "W_s": lambda k: cscale(I4, (-8, 0)),
            "K_t": lambda k: cscale(GAM[0], (-1, 0)), "W_t": lambda k: cscale(I4, (-1, 0))}
ok(all(ceq(bwd_of(fwd16(nm, d)), P13A_BWD[nm](d + 1)) for nm in P13A_BWD for d in range(nd) if fwd16(nm, d) is not None),
   "backward rule g5 Gam^dag g5 reproduces the P1.3a (archived) chi = 1 backward blocks exactly")
ok(ceq(bwd_of(fwd16("SI", 0)), cscale(GAM[0], (0, 8))) and ceq(bwd_of(fwd16("TA", 3)), cscale(I4, (0, -1)))
   and ceq(bwd_of(fwd16("TB", 3)), cscale(GAM[0], (0, 1))) and ceq(bwd_of(fwd16("SG", 0)), cscale(cmul(GAM[0], GAM[1]), (-8, 0))),
   "T-tie backward blocks: SI -> +8i g0, TA -> -i, TB -> +i g0, SG -> -8 g0 g1 (exact)")


def onsite16(name):
    if name == "MASS":
        return cscale(I4, (16, 0))
    if name == "ON":
        return cscale(GAM[0], (0, 16))
    return None


def build_exact(name):
    re, im = np.zeros((NN, NN), np.int64), np.zeros((NN, NN), np.int64)
    os_ = onsite16(name)
    if os_ is not None:
        return np.kron(np.eye(ns, dtype=np.int64), os_[0]), np.kron(np.eye(ns, dtype=np.int64), os_[1])
    for d, disp in enumerate(DIRS):
        F = fwd16(name, d)
        if F is None:
            continue
        B = bwd_of(F)
        rev = tuple(-v for v in disp)
        for x, site in enumerate(SITES):
            y, z = IDX[v61.periodic_shift(site, disp)], IDX[v61.periodic_shift(site, rev)]
            s1, s2 = v61.antiperiodic_sign(site, disp), v61.antiperiodic_sign(site, rev)
            re[4 * x:4 * x + 4, 4 * y:4 * y + 4] += s1 * F[0]
            im[4 * x:4 * x + 4, 4 * y:4 * y + 4] += s1 * F[1]
            re[4 * x:4 * x + 4, 4 * z:4 * z + 4] += s2 * B[0]
            im[4 * x:4 * x + 4, 4 * z:4 * z + 4] += s2 * B[1]
    return re, im


def build_float(name, theta):
    """16 * piece at link phases theta (forward term of link (x,d) carries e^{i theta}, its backward term e^{-i theta})."""
    os_ = onsite16(name)
    if os_ is not None:
        return np.kron(np.eye(ns), os_[0] + 1j * os_[1])
    out = np.zeros((NN, NN), complex)
    for d, disp in enumerate(DIRS):
        F = fwd16(name, d)
        if F is None:
            continue
        B = bwd_of(F)
        Fc, Bc = F[0] + 1j * F[1], B[0] + 1j * B[1]
        rev = tuple(-v for v in disp)
        for x, site in enumerate(SITES):
            y, z = IDX[v61.periodic_shift(site, disp)], IDX[v61.periodic_shift(site, rev)]
            s1, s2 = v61.antiperiodic_sign(site, disp), v61.antiperiodic_sign(site, rev)
            out[4 * x:4 * x + 4, 4 * y:4 * y + 4] += s1 * Fc * np.exp(1j * theta[x * nd + d])
            out[4 * x:4 * x + 4, 4 * z:4 * z + 4] += s2 * Bc * np.exp(-1j * theta[z * nd + d])
    return out


EX = {nm: build_exact(nm) for nm in PIECES}
theta0 = np.zeros(NL)
theta_det = np.array([((l + 1) * 3) % 17 / 7.0 for l in range(NL)])      # deterministic non-flat links (Q53 / P1.2a / P1.2b / P1.3a)
lam = np.array([((x + 2) * 5) % 11 / 3.0 for x in range(ns)])            # deterministic site phases -> pure-gauge links
theta_pg = np.array([lam[l // nd] - lam[IDX[v61.periodic_shift(SITES[l // nd], DIRS[l % nd])]] for l in range(NL)])
GAMMA5 = np.kron(np.eye(ns), g5_np)
for nm in PIECES:
    re, im = EX[nm]
    ok(np.array_equal(build_float(nm, theta0), re + 1j * im), f"{nm}: float builder at flat links == exact Gaussian-integer piece")
    hn = GAMMA5 @ build_float(nm, theta_det)
    ok(np.abs(hn - hn.conj().T).max() < 1e-12, f"{nm}: g5 * piece is Hermitian at the deterministic non-flat links (gauge-covariant, linear in U)")

c0 = {"MASS": 3 * R + 1 - M, "K_s": Fr(1), "W_s": R, "K_t": Fr(1), "W_t": Fr(1)}


def X_float(c, theta):
    return sum(float(c.get(nm, 0)) * build_float(nm, theta) for nm in PIECES) / 16.0


for lbl, th in (("flat", theta0), ("deterministic non-flat", theta_det)):
    arch = v61.wilson_operator_from_links(np.exp(1j * th.reshape(ns, nd))) - float(M) * np.eye(NN)
    err = np.abs(X_float(c0, th) - arch).max()
    ok(err < 1e-13, f"archived point c0 reproduces v61 D_W - M at {lbl} links (max diff {err:.1e})")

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
ok(np.array_equal(np.linalg.matrix_power(T, 6), -E48) and np.array_equal(T @ T.T, E48), "T: signed permutation with T^6 = -1 (antiperiodic)")
P8 = sum(np.linalg.matrix_power(S[0], a) @ np.linalg.matrix_power(S[1], b) @ np.linalg.matrix_power(S[2], cc)
         for a, b, cc in itertools.product((0, 1), repeat=3))
ok(np.array_equal(P8 @ P8, 8 * P8), "P8 = sum_s S^s = 8 P0 (P0 = spatially uniform projector)")


def kron2(A, B):
    return np.kron(A, B[0]), np.kron(A, B[1])


SUMS = S[0] + S[1] + S[2]
ok(ceq(EX["SG"], (0 * EX["SG"][0], 0 * EX["SG"][1])),
   "SG(0) = 0 exactly: the spatial g0 g_k T-tie piece cancels at flat links (like K_s; N_s = 2), invisible to every flat-link functional")
ok(ceq(EX["SI"], kron2(SUMS, cscale(GAM[0], (0, 16)))), "SI(0) = i sum_k S_k (x) g0  (exact)")
ok(ceq(EX["ON"], kron2(E48, cscale(GAM[0], (0, 16)))), "ON = i 1 (x) g0 on every site  (exact; P1.2a on-site T-tie insertion, h-form i g5 g0)")
ok(ceq(EX["TA"], kron2(P8 @ (T - T.T), cscale(I4, iI))), "TA(0) = (P8/16)(T - T^-1) (x) i = P0 (T - T^-1)/2 (x) i  (exact)")
ok(ceq(EX["TB"], kron2(P8 @ (T + T.T), cscale(GAM[0], iI))), "TB(0) = (P8/16)(T + T^-1) (x) i g0 = P0 (T + T^-1)/2 (x) i g0  (exact)")
Q = np.kron(8 * E48 - P8, np.eye(4, dtype=np.int64))
ok(all(not (EX[nm][0] @ Q).any() and not (EX[nm][1] @ Q).any() for nm in ("TA", "TB")),
   "TA, TB annihilate the 7 spatial momenta p != 0: the T-tie adds no temporal hop to any static sector")
# holonomy identity: d/dphi [e^{i phi} F] = i F (forward), d/dphi [e^{-i phi} B] = -i B (backward), on every temporal link
ok(all(ceq(cscale(fwd16("K_t", d), iI), fwd16("TB", d)) and ceq(cscale(bwd_of(fwd16("K_t", d)), (0, -1)), bwd_of(fwd16("TB", d)))
       and ceq(cscale(fwd16("W_t", d), iI), cscale(fwd16("TA", d), (-1, 0)))
       and ceq(cscale(bwd_of(fwd16("W_t", d)), (0, -1)), cscale(bwd_of(fwd16("TA", d)), (-1, 0))) for d in range(3, nd)),
   "holonomy identity (exact, block level, any link field): d/dphi K_t(theta_t + phi) = TB and d/dphi W_t(theta_t + phi) = -TA; "
   "so the uniform temporal phase acts as kt TB - rt TA, = rt (TB - TA) when kt = rt")
phi = 1e-6
th_p = theta_det + np.array([phi if (l % nd) >= 3 else 0.0 for l in range(NL)])
th_m = theta_det - np.array([phi if (l % nd) >= 3 else 0.0 for l in range(NL)])
der = (X_float(c0, th_p) - X_float(c0, th_m)) / (2 * phi)
pred = (build_float("TB", theta_det) - build_float("TA", theta_det)) / 16.0
ok(np.abs(der - pred).max() < 1e-8, f"float cross-check at non-flat links: d/dphi X(c0; theta_t + phi) == TB - TA (max diff {np.abs(der - pred).max():.1e})")

# ----------------------------------------------------------------------------- Part B
print("== Part B: closed-form spectrum and exact determinant of the T-tied family at flat links ==")
P0S = [(2 * n + 1) * math.pi / 6 for n in range(6)]


def params(c):
    """exact sector data. c: dict piece -> Fraction (T-tied entries already summed over sources)."""
    g = lambda nm: sp.Rational(c.get(nm, Fr(0)).numerator, c.get(nm, Fr(0)).denominator)
    m, ks, rs, kt, rt = (g(nm) for nm in CHI1)
    eon, esi, esg, eta, etb = (g(nm) for nm in TTIE)
    a = m - 3 * rs
    mu = {j: a + 2 * j * rs for j in (1, 2, 3)}
    e = {j: eon + (3 - 2 * j) * esi for j in (1, 2, 3)}
    out = {"a": a, "mu": mu, "e": e}
    for sg in (1, -1):
        out[("a'", sg)] = a + sp.I * sg * (eon + 3 * esi)
        out[("al", sg)] = (rt - sg * kt - sp.I * (eta + sg * etb)) / 2
        out[("be", sg)] = (rt + sg * kt + sp.I * (eta - sg * etb)) / 2
    return out


def closed_spectrum(c):
    P = params(c)
    ev = []
    for j, mult in ((1, 3), (2, 3), (3, 1)):
        w = math.sqrt(float(P["mu"][j]) ** 2 + float(P["e"][j]) ** 2)
        ev += [w, -w] * (2 * 6 * mult)
    ap, al, be = (complex(P[(k, 1)]) for k in ("a'", "al", "be"))
    for p0 in P0S:
        w = abs(ap - al * np.exp(1j * p0) - be * np.exp(-1j * p0))
        ev += [w, w, -w, -w]
    return np.sort(np.array(ev))


def F(*v):
    return [Fr(x) for x in v]


def cpt(chi1, tt):
    return dict(zip(PIECES, list(chi1) + list(tt)))


C0V = [c0[nm] for nm in CHI1]
POINTS = [
    ("G1 generic T-tie", cpt(F(Fr(1, 2), Fr(3, 2), Fr(1, 3), 2, 1), F(Fr(1, 3), Fr(-1, 4), Fr(2, 5), Fr(1, 2), Fr(1, 7)))),
    ("G2 archived c0 + C13-compatible T-tie", cpt(C0V, F(Fr(1, 5), Fr(1, 10), 3, Fr(-1, 3), Fr(1, 3)))),
    ("G3 C13-compatible, kt = rt = 3/2", cpt(F(2, Fr(1, 2), Fr(1, 4), Fr(3, 2), Fr(3, 2)), F(Fr(-2, 3), Fr(1, 6), Fr(-1, 2), Fr(2, 5), Fr(-2, 5)))),
    ("G4 r_t = -k_t branch, eta = etb", cpt(F(Fr(5, 4), 1, Fr(1, 4), Fr(-1, 2), Fr(1, 2)), F(Fr(1, 4), 0, 1, Fr(1, 3), Fr(1, 3)))),
    ("G5 archived c0, pure T-tie temporal TA only", cpt(C0V, F(0, 0, 0, Fr(1, 4), 0))),
]
for lbl, c in POINTS:
    for th_lbl, th in (("flat", theta0), ("pure gauge", theta_pg)):
        hn = GAMMA5 @ X_float(c, th)
        ok(np.abs(hn - hn.conj().T).max() < 1e-13, f"{lbl}, {th_lbl}: h Hermitian")
        evs = np.linalg.eigvalsh(hn)
        err = np.abs(evs - closed_spectrum(c)).max()
        ok(err < 1e-11 and np.abs(evs).min() > 1e-6, f"{lbl}, {th_lbl} links: spectrum == closed form (max diff {err:.1e}); gapped, "
                                                     f"sea {int((evs < 0).sum())}/{int((evs > 0).sum())}")


def D6(a, al, be):
    return (a ** 2 + (al - be) ** 2) * (a ** 4 - a ** 2 * (al ** 2 + 4 * al * be + be ** 2) + (al ** 2 + al * be + be ** 2) ** 2)


def det_formula(c):
    P = params(c)
    st = 1
    for j, mult in ((1, 3), (2, 3), (3, 1)):
        st *= (P["mu"][j] ** 2 + P["e"][j] ** 2) ** (12 * mult)
    d6 = sp.expand(D6(P[("a'", 1)], P[("al", 1)], P[("be", 1)]))
    d6m = sp.expand(D6(P[("a'", -1)], P[("al", -1)], P[("be", -1)]))
    ok(sp.expand(d6m - sp.conjugate(d6)) == 0, "  det X_- = conj(det X_+) (exact)")
    abs2 = sp.nsimplify(sp.expand(d6 * sp.conjugate(d6)))
    val = sp.Rational(st) * abs2 ** 2
    return Fr(int(sp.numer(val)), int(sp.denom(val)))


def det_exact_sq(c):
    D = 1
    for v in c.values():
        D = D * v.denominator // math.gcd(D, v.denominator)
    re = sum(int(v * D) * EX[nm][0] for nm, v in c.items())
    im = sum(int(v * D) * EX[nm][1] for nm, v in c.items())
    big = np.block([[re, -im], [im, re]])
    dt = flint.fmpz_mat(big.tolist()).det()
    return Fr(int(dt), (16 * D) ** 384)


DET_POINTS = [POINTS[0], POINTS[1],
              ("W1 wall mu_1 = 0 with e_1 = 0 (det = 0)", cpt(F(Fr(1, 2), 1, Fr(1, 2), 1, 1), F(Fr(1, 3), Fr(-1, 3), 1, Fr(1, 4), Fr(1, 5)))),
              ("W2 same wall mu_1 = 0 but e_1 != 0 (T-tie opens it)", cpt(F(Fr(1, 2), 1, Fr(1, 2), 1, 1), F(Fr(1, 3), Fr(1, 3), 1, Fr(1, 4), Fr(1, 5))))]
for lbl, c in DET_POINTS:
    lhs, rhs = det_exact_sq(c), det_formula(c)
    ok(lhs == rhs ** 2, f"exact determinant at {lbl}: |det X|^2 (flint, 384 x 384) == formula^2 (det X = {'0' if rhs == 0 else 'nonzero, > 0'})")

# ----------------------------------------------------------------------------- Part C
print("== Part C: the propagating p = 0 sector is a complex ring operator; Hankel test over C ==")
T6 = sp.zeros(6, 6)
for t in range(6):
    T6[t, (t + 1) % 6] = -1 if t == 5 else 1
SLICE = [[x for x, s in enumerate(SITES) if s[0] == t] for t in range(6)]


def sector_matrix(c, sigma):
    """exact complex 6x6 matrix of X on span{U_t (x) v_sigma}, v_sigma = (1, 0, sigma, 0), with an exact invariance check."""
    v = np.array([1, 0, sigma, 0], dtype=object)
    U = []
    for t in range(6):
        vec = np.zeros(NN, dtype=object)
        for x in SLICE[t]:
            vec[4 * x:4 * x + 4] = v
        U.append(vec)
    Xre = sum(np.array(EX[nm][0], dtype=object) * cv for nm, cv in c.items())
    Xim = sum(np.array(EX[nm][1], dtype=object) * cv for nm, cv in c.items())
    Ms = sp.zeros(6, 6)
    for t in range(6):
        col_re, col_im = Xre.dot(U[t]), Xim.dot(U[t])
        rre, rim = np.zeros(NN, dtype=object), np.zeros(NN, dtype=object)
        for tp in range(6):
            er, ei = Fr(U[tp].dot(col_re)) / 256, Fr(U[tp].dot(col_im)) / 256
            Ms[tp, t] = sp.Rational(er.numerator, er.denominator) + sp.I * sp.Rational(ei.numerator, ei.denominator)
            rre, rim = rre + U[tp] * er * 16, rim + U[tp] * ei * 16
        if any(col_re[i] != rre[i] or col_im[i] != rim[i] for i in range(NN)):
            return None
    return Ms


for lbl, c in POINTS[:3]:
    P = params(c)
    for sigma in (1, -1):
        Ms = sector_matrix(c, sigma)
        ok(Ms is not None, f"{lbl}, sigma = {sigma:+d}: span{{U_t (x) v_sigma}} is invariant under the T-tied X (exact)")
        ok(sp.expand(Ms - (P[("a'", sigma)] * sp.eye(6) - P[("al", sigma)] * T6 - P[("be", sigma)] * T6.T)) == sp.zeros(6, 6),
           f"{lbl}, sigma = {sigma:+d}: X_sigma = a' - alpha' T6 - beta' T6^-1 with a' = a + i sigma (eon + 3 esi), "
           f"alpha' = (rt - sigma kt - i(eta + sigma etb))/2, beta' = (rt + sigma kt + i(eta - sigma etb))/2")

a_, al_, be_ = sp.symbols("a alpha beta")          # complex symbols (no real assumption)
Xs = a_ * sp.eye(6) - al_ * T6 - be_ * T6.T
dets = sp.factor(Xs.det())
ok(sp.expand(dets - D6(a_, al_, be_)) == 0, "det X_sigma = D6(a, alpha, beta) as a polynomial identity (valid over C)")
adj = Xs.adjugate()
g = [sp.cancel(adj[t, 0] / dets) for t in range(6)]
for t in (1, 2, 3):
    ok(sp.cancel(g[t] * g[t + 2] - g[t + 1] ** 2 + al_ ** (4 - t) * be_ ** t / dets) == 0,
       f"Hankel g({t})g({t + 2}) - g({t + 1})^2 = -alpha^{4 - t} beta^{t} / det X_sigma: a rational identity, valid for complex a, alpha, beta")
ok(all(sp.cancel(g[t] - a_ ** (5 - t) * be_ ** t / (a_ ** 6 + be_ ** 6)).subs(al_, 0) == 0 for t in range(6)),
   "alpha = 0: g(t) = a^(5-t) beta^t / (a^6 + beta^6) exactly (t = 0..5): one geometric sequence, ratio beta/a")


def single_pole_exact(Ms):
    G = Ms.inv()
    return all(sp.expand(G[t, 0] * G[t + 2, 0] - G[t + 1, 0] ** 2) == 0 for t in (1, 2, 3))


for lbl, c in POINTS:
    P = params(c)
    prod = sp.expand(P[("al", 1)] * P[("be", 1)])
    for sigma in (1, -1):
        Xsg = P[("a'", sigma)] * sp.eye(6) - P[("al", sigma)] * T6 - P[("be", sigma)] * T6.T
        single = single_pole_exact(Xsg)
        ok(single == (prod == 0), f"{lbl}, sigma = {sigma:+d}: single exponential = {single}; alpha'_+ beta'_+ = {prod}")
ok(sp.expand(params(POINTS[0][1])[("al", -1)] * params(POINTS[0][1])[("be", -1)]
             - sp.conjugate(params(POINTS[0][1])[("al", 1)] * params(POINTS[0][1])[("be", 1)])) == 0,
   "alpha'_- beta'_- = conj(alpha'_+ beta'_+): one criterion for both g0 sectors")

# ----------------------------------------------------------------------------- Part D
print("== Part D: C13 on an open set of sources (classification of the tied temporal direction) ==")
s3, s5, tX, tY = sp.symbols("s3 s5 tX tY", real=True)
dkt = sp.symbols("dkt3 dkt5", real=True)
drt = sp.symbols("drt3 drt5", real=True)
e3 = sp.symbols("e3X e3Y", real=True)
e4 = sp.symbols("e4X e4Y", real=True)
kt_y = 1 + s3 * dkt[0] + s5 * dkt[1]
rt_y = 1 + s3 * drt[0] + s5 * drt[1]
eta_y = tX * e3[0] + tY * e3[1]
etb_y = tX * e4[0] + tY * e4[1]
alp = (rt_y - kt_y - sp.I * (eta_y + etb_y)) / 2
bep = (rt_y + kt_y + sp.I * (eta_y - etb_y)) / 2
ok(alp.subs({s3: 0, s5: 0, tX: 0, tY: 0}) == 0 and bep.subs({s3: 0, s5: 0, tX: 0, tY: 0}) == 1,
   "at y = 0: alpha'_+ = 0 and beta'_+ = 1, so beta'_+ is a non-zero polynomial in the source invariants")
coeffs = sp.Poly(sp.expand(2 * alp), s3, s5, tX, tY).as_dict()
expect = {(1, 0, 0, 0): drt[0] - dkt[0], (0, 1, 0, 0): drt[1] - dkt[1],
          (0, 0, 1, 0): -sp.I * (e3[0] + e4[0]), (0, 0, 0, 1): -sp.I * (e3[1] + e4[1])}
ok(all(sp.expand(coeffs.get(k, 0) - v) == 0 for k, v in expect.items()) and set(coeffs) <= set(expect),
   "2 alpha'_+ = sum_alpha s_alpha (drt - dkt)_alpha - i sum_beta t_beta (e3 + e4)_beta: affine, no constant term")
# open-set argument: alpha'_+ beta'_+ == 0 on an open set => identically (polynomial); C[y] integral domain; beta'_+ != 0
# => alpha'_+ == 0 => every coefficient vanishes (s3, s5, tX, tY linearly independent: s1.map_spec, dim (1,1) = 4).
sol = sp.solve([sp.re(v) for v in expect.values()] + [sp.im(v) for v in expect.values()], list(drt) + list(e3), dict=True)
ok(sol == [{drt[0]: dkt[0], drt[1]: dkt[1], e3[0]: -e4[0], e3[1]: -e4[1]}],
   "C13 on an open source set  <=>  drt_alpha = dkt_alpha (alpha = 3, 5) and e3_beta = -e4_beta (beta = X, Y)")
ok(sp.expand((alp * bep).subs({drt[0]: dkt[0], drt[1]: dkt[1], e3[0]: -e4[0], e3[1]: -e4[1]})) == 0,
   "conversely, on that subspace alpha'_+ beta'_+ == 0 identically in y (single pole wherever X is invertible and a' beta' != 0)")
# exact sweep: a compatible direction keeps one pole at sample sources; an incompatible one does not
comp = {"MASS": Fr(1, 3), "K_s": 0, "W_s": Fr(1, 9), "K_t": Fr(1, 5), "W_t": Fr(1, 5)}
tdir_ok = {"ON": Fr(1, 2), "SI": Fr(-1, 6), "SG": Fr(2), "TA": Fr(-1, 4), "TB": Fr(1, 4)}
tdir_bad = {"ON": Fr(1, 2), "SI": Fr(-1, 6), "SG": Fr(2), "TA": Fr(1, 4), "TB": Fr(1, 4)}
for tag, tdir, want in (("compatible", tdir_ok, True), ("incompatible (e3 = +e4)", tdir_bad, False)):
    res = []
    for sv, tv in ((Fr(1, 3), Fr(1, 2)), (Fr(2), Fr(-3, 2)), (Fr(1, 7), Fr(5))):
        c = {nm: c0.get(nm, Fr(0)) + sv * comp.get(nm, Fr(0)) + tv * tdir.get(nm, Fr(0)) for nm in PIECES}
        P = params(c)
        res.append(single_pole_exact(P[("a'", 1)] * sp.eye(6) - P[("al", 1)] * T6 - P[("be", 1)] * T6.T))
    ok(all(r == want for r in res), f"archived c0 + s * (R-even, dkt = drt) + t * (T-tie {tag}) at 3 sources: single pole = {res}")

# ----------------------------------------------------------------------------- Part E
print("== Part E: after C13 the T-tie is an imaginary chemical potential plus a modulus change ==")
for lbl, c in (POINTS[1], POINTS[2]):
    P = params(c)
    ap, bp = complex(P[("a'", 1)]), complex(P[("be", 1)])
    ok(P[("al", 1)] == 0, f"{lbl}: alpha'_+ = 0 (C13-compatible)")
    th_ = np.angle(ap) - np.angle(bp)
    A_, B_ = abs(ap), abs(bp)
    pred = []
    for j, mult in ((1, 3), (2, 3), (3, 1)):
        w = math.hypot(float(P["mu"][j]), float(P["e"][j]))
        pred += [w, -w] * (2 * 6 * mult)
    for p0 in P0S:
        w = math.sqrt(A_ ** 2 + B_ ** 2 - 2 * A_ * B_ * math.cos(p0 + th_))
        pred += [w, w, -w, -w]
    evs = np.linalg.eigvalsh(GAMMA5 @ X_float(c, theta0))
    ok(np.abs(evs - np.sort(pred)).max() < 1e-11,
       f"{lbl}: p = 0 spectrum = archived form sqrt(A^2 + B^2 - 2AB cos(p0 + theta)), A = |a'| = {A_:.6f}, B = |beta'| = {B_:.6f}, "
       f"theta = arg a' - arg beta' = {th_:.6f}: p0 -> p0 + theta")
    Gt = (P[("a'", 1)] * sp.eye(6) - P[("be", 1)] * T6.T).inv()
    ok(all(sp.expand(Gt[t, 0] - P[("a'", 1)] ** (5 - t) * P[("be", 1)] ** t / (P[("a'", 1)] ** 6 + P[("be", 1)] ** 6)) == 0 for t in range(6)),
       f"{lbl}: g(t) = a'^(5-t) beta'^t / (a'^6 + beta'^6) exactly; complex ratio beta'/a'")
# exact holonomy comparison: uniform temporal phase phi on c0 is p0 -> p0 + phi with NO modulus change
phi0 = 0.37
thh = np.array([phi0 if (l % nd) >= 3 else 0.0 for l in range(NL)])
a0 = float(1 - M)
pred = []
for j, mult in ((1, 3), (2, 3), (3, 1)):
    w = float(1 - M + 2 * j * R)
    pred += [w, -w] * (2 * 6 * mult)
for p0 in P0S:
    w = math.sqrt(a0 ** 2 + 1 - 2 * a0 * math.cos(p0 + phi0))
    pred += [w, w, -w, -w]
evs = np.linalg.eigvalsh(GAMMA5 @ X_float(c0, thh))
ok(np.abs(evs - np.sort(pred)).max() < 1e-11, "exact U(1) holonomy phi = 0.37 on every temporal link of c0: p0 -> p0 + phi, moduli unchanged")
w_, e0_, rt_, a_s = sp.symbols("w e0 r_t a", real=True)
Eexpr = sp.log((rt_ ** 2 + w_ ** 2) / (a_s ** 2 + e0_ ** 2)) / 2
ok(sp.simplify(Eexpr.subs({w_: -w_, e0_: -e0_}) - Eexpr) == 0,
   "pole energy E = (1/2) ln((rt^2 + w^2)/(a^2 + e0^2)) is EVEN in the tied source (w, e0 odd): first-order shift = 0")
lam_ = sp.symbols("lambda", positive=True)
a_p, rt_p = sp.symbols("a_p r_p", positive=True)
E_lam = (sp.log((rt_p ** 2 + lam_ ** 2 * w_ ** 2) / (a_p ** 2 + lam_ ** 2 * e0_ ** 2)) / 2)
ser = sp.series(E_lam, lam_, 0, 4).removeO()
ok(sp.simplify(ser - (sp.log(rt_p / a_p) + lam_ ** 2 * (w_ ** 2 / (2 * rt_p ** 2) - e0_ ** 2 / (2 * a_p ** 2)))) == 0,
   "second order (tied source scaled by lambda, a, rt > 0): E = ln(rt/a) + lambda^2 (w^2/(2 rt^2) - e0^2/(2 a^2)) + O(lambda^4): "
   "the linear join is NOT a pure holonomy (it also rescales |a'| and |beta'|)")
r_lin = sp.Abs(rt_ - sp.I * w_)
ok(sp.simplify(r_lin ** 2 - (rt_ ** 2 + w_ ** 2)) == 0,
   "beta'_+ = rt - i w = sqrt(rt^2 + w^2) e^{-i arctan(w/rt)}: holonomy arctan(w/rt) composed with rt -> sqrt(rt^2 + w^2)")

print(f"\nP1.3b certificate: {N_OK} checks passed.")
