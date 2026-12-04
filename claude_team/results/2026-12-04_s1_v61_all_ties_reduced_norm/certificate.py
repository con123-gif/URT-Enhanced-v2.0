#!/usr/bin/env python3
"""P1.3c (lane s1): ONE argument for every tie of the range-<=1 neutral (1,1) join on v61 at flat links.

Rows (P1.2b table under G1, D-language, backward block g5 Gam^dag g5; on-site insertions from P1.2a; cited, CI-certified there):
    tie   on-site Om   spatial (F/2): SI, SG          temporal (s_l F/16): TA (antisym), TB (sym)
    P     g5 g0        g5 g0,  g5 g0 g_k             i g5,       g5 g0
    T     i g0         i g0,   g0 g_k                i,          i g0
    eps   g5           g5,     i g5 g_k              i g5 g0,    g5
plus the chi = 1 Wilson family (MASS, K_s, W_s, K_t, W_t) carried by the R-even sources (P1.3a).

Part A  all 20 pieces exact (x16 Gaussian integers); g5*piece Hermitian at non-flat links; uniform flat-link forms:
        SG(0) = 0, SI(0) = sum_k S_k (x) Om, TA(0) = P0 (T - T^-1)/2 (x) F_a, TB(0) = P0 (T + T^-1)/2 (x) F_s, with
        F_s = Om and F_a = c Om g0 (c = i for P and eps, 1 for T).
Part B  the p = 0 sector of every piece is exactly A (x) 1 - B (x) T6 - C (x) T6^-1 with A, B, C in the algebra
        Alg = <g0, g5> = M2(C) (x) 1_spin; C = g5 B^dag g5; g5 A^dag g5 = A.
Part C  reduced norm N on Alg (Pauli basis 1, g5, i g5 g0, g0): x x~ = N(x) 1, det4 x = N(x)^2.  P(z) = N(zA - z^2 B - C):
        p4 = N(B), p0 = N(C) = conj N(B).  So #roots in C* is 4 if N(B) != 0 and <= 2 if N(B) = 0.  N(B) per tie (symbolic).
Part D  C13 on an open source set, every tie: drt = dkt; P: e_a = e_s = 0; T: e_a = -e_s; eps: e_a = e_s = 0.
Part E  after C13: B = b P-, C = conj(b) P+; P(z) = -z [b(a0+a3) z^2 - (N(A)+|b|^2) z + conj(b)(a0-a3)];
        P-tie: spectrum +-sqrt(E(p0)^2 + e0^2); eps-tie: e0 +- E(p0); static sectors P: +-sqrt(mu^2+e^2), eps: e +- mu.
Part F  exact finite-ring cross-check: block-Hankel rank of G(t) = X0^-1[t,0] is 2 (reduced) iff N(B) = 0, else 4;
        the RESUME conjecture "BC = CB = 0" is not necessary (exact counterexample with N(B) = 0, BC != 0).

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
spec = importlib.util.spec_from_file_location("v61_s1_p13c", SRC)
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
print("== Part A: the 20 pieces (chi = 1 family + P, T, eps rows), exact Gaussian integers x16 ==")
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


def cscale(A, z):
    return z[0] * A[0] - z[1] * A[1], z[0] * A[1] + z[1] * A[0]


def ceq(A, B):
    return np.array_equal(A[0], B[0]) and np.array_equal(A[1], B[1])


def cneg(A):
    return -A[0], -A[1]


GAM = [gint(g) for g in gam_np]
G5 = gint(g5_np)
I4 = (np.eye(4, dtype=np.int64), np.zeros((4, 4), np.int64))
G0 = GAM[0]
G5G0 = cmul(G5, G0)
iI = (0, 1)
R, M = Fr(v61.R_EXACT), Fr(v61.M_EXACT)
SITES, DIRS, IDX = v61.SITES, v61.DIRECTIONS, v61.SITE_INDEX
ns, nd = len(SITES), len(DIRS)
NL, NN = ns * nd, 4 * ns
ok((ns, nd, NL, v61.NT, v61.NS) == (48, 11, 528, 6, 2), "archived lattice: 48 sites, 3 spatial + 8 temporal directions, 528 links")

# tie data: on-site Om, spatial F for SI (no k) and SG (k-dependent), temporal F_a (TA) and F_s (TB)
TIES = {
    "P": {"Om": G5G0, "SI": G5G0, "SG": lambda k: cmul(G5G0, GAM[k]), "TA": cscale(G5, iI), "TB": G5G0, "c": (0, 1)},
    "T": {"Om": cscale(G0, iI), "SI": cscale(G0, iI), "SG": lambda k: cmul(G0, GAM[k]), "TA": cscale(I4, iI), "TB": cscale(G0, iI), "c": (1, 0)},
    "E": {"Om": G5, "SI": G5, "SG": lambda k: cscale(cmul(G5, GAM[k]), iI), "TA": cscale(G5G0, iI), "TB": G5, "c": (0, 1)},
}
CHI1 = ("MASS", "K_s", "W_s", "K_t", "W_t")
TPIECES = ("ON", "SI", "SG", "TA", "TB")
PIECES = list(CHI1) + [f"{nm}_{t}" for t in TIES for nm in TPIECES]


def fwd16(name, d):
    sp_dir = d < 3
    k = d + 1
    if name in CHI1:
        table = {("K_s", True): cscale(GAM[k], (8, 0)) if sp_dir else None, ("W_s", True): cscale(I4, (-8, 0)),
                 ("K_t", False): G0, ("W_t", False): cscale(I4, (-1, 0))}
        return table.get((name, sp_dir))
    nm, t = name.split("_")
    row = TIES[t]
    if nm == "SI" and sp_dir:
        return cscale(row["SI"], (8, 0))
    if nm == "SG" and sp_dir:
        return cscale(row["SG"](k), (8, 0))
    if nm in ("TA", "TB") and not sp_dir:
        return row[nm]
    return None


def bwd_of(F):
    return cmul(cmul(G5, cdag(F)), G5)


def onsite16(name):
    if name == "MASS":
        return cscale(I4, (16, 0))
    if name.startswith("ON_"):
        return cscale(TIES[name[3:]]["Om"], (16, 0))
    return None


def build_exact(name):
    os_ = onsite16(name)
    if os_ is not None:
        return np.kron(np.eye(ns, dtype=np.int64), os_[0]), np.kron(np.eye(ns, dtype=np.int64), os_[1])
    re, im = np.zeros((NN, NN), np.int64), np.zeros((NN, NN), np.int64)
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


# the tie rows: backward symmetry of the temporal pieces and the uniform structure F_s = Om, F_a = c Om g0
for t, row in TIES.items():
    ok(ceq(bwd_of(row["TB"]), row["TB"]) and ceq(bwd_of(row["TA"]), cneg(row["TA"])),
       f"tie {t}: temporal TB is backward-symmetric (g5 F^dag g5 = +F), TA backward-antisymmetric (= -F)")
    ok(ceq(row["TB"], row["Om"]) and ceq(row["TA"], cscale(cmul(row["Om"], G0), row["c"])) and ceq(row["SI"], row["Om"]),
       f"tie {t}: F_s = Om (= the P1.2a on-site insertion), F_a = c Om g0 with c = {complex(*row['c'])}, spatial SI dressing = Om")
    om = row["Om"]
    h_om = cmul(G5, om)
    ok(ceq(cdag(h_om), h_om), f"tie {t}: g5 Om is Hermitian (on-site insertion admissible)")
ok(ceq(cmul(G0, G5), cneg(cmul(G5, G0))) and ceq(cmul(G5G0, G0), cneg(cmul(G0, G5G0))),
   "Om_P = g5 g0 and Om_eps = g5 anticommute with g0; Om_T = i g0 commutes: the P- and eps-rows break the g0 sectors")

EX = {nm: build_exact(nm) for nm in PIECES}
theta0 = np.zeros(NL)
theta_det = np.array([((l + 1) * 3) % 17 / 7.0 for l in range(NL)])
lam = np.array([((x + 2) * 5) % 11 / 3.0 for x in range(ns)])
theta_pg = np.array([lam[l // nd] - lam[IDX[v61.periodic_shift(SITES[l // nd], DIRS[l % nd])]] for l in range(NL)])
GAMMA5 = np.kron(np.eye(ns), g5_np)
worst = 0.0
for nm in PIECES:
    re, im = EX[nm]
    if not np.array_equal(build_float(nm, theta0), re + 1j * im):
        ok(False, f"{nm}: float builder at flat links == exact piece")
    hn = GAMMA5 @ build_float(nm, theta_det)
    worst = max(worst, np.abs(hn - hn.conj().T).max())
ok(worst < 1e-12, f"all 20 pieces: float builder == exact piece at flat links, and g5*piece Hermitian at the deterministic non-flat links "
                  f"(max {worst:.1e})")
c0 = {"MASS": 3 * R + 1 - M, "K_s": Fr(1), "W_s": R, "K_t": Fr(1), "W_t": Fr(1)}


def X_float(c, theta):
    return sum(float(c.get(nm, 0)) * build_float(nm, theta) for nm in c) / 16.0


arch = v61.wilson_operator_from_links(np.exp(1j * theta_det.reshape(ns, nd))) - float(M) * np.eye(NN)
ok(np.abs(X_float(c0, theta_det) - arch).max() < 1e-13, "archived point c0 reproduces v61 D_W - M at non-flat links")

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
P8 = sum(np.linalg.matrix_power(S[0], a) @ np.linalg.matrix_power(S[1], b) @ np.linalg.matrix_power(S[2], cc)
         for a, b, cc in itertools.product((0, 1), repeat=3))
SUMS = S[0] + S[1] + S[2]


def kron2(A, B):
    return np.kron(A, B[0]), np.kron(A, B[1])


ZERO = (np.zeros((NN, NN), np.int64), np.zeros((NN, NN), np.int64))
for t, row in TIES.items():
    ok(ceq(EX[f"SG_{t}"], ZERO), f"tie {t}: SG(0) = 0 exactly (the g_k-carrying spatial piece cancels at flat links, N_s = 2)")
    ok(ceq(EX[f"SI_{t}"], kron2(SUMS, cscale(row["Om"], (16, 0)))) and ceq(EX[f"ON_{t}"], kron2(E48, cscale(row["Om"], (16, 0)))),
       f"tie {t}: SI(0) = sum_k S_k (x) Om and ON = 1 (x) Om (exact)")
    ok(ceq(EX[f"TA_{t}"], kron2(P8 @ (T - T.T), row["TA"])) and ceq(EX[f"TB_{t}"], kron2(P8 @ (T + T.T), row["TB"])),
       f"tie {t}: TA(0) = P0 (T - T^-1)/2 (x) F_a, TB(0) = P0 (T + T^-1)/2 (x) F_s (exact); both annihilate p != 0")

# ----------------------------------------------------------------------------- Part B
print("== Part B: the p = 0 sector of every piece is a ring operator with coefficients in Alg = <g0, g5> ==")
SLICE = [[x for x, s in enumerate(SITES) if s[0] == t] for t in range(6)]
T6 = sp.zeros(6, 6)
for t in range(6):
    T6[t, (t + 1) % 6] = -1 if t == 5 else 1


def sym4(A):
    return sp.Matrix(4, 4, lambda i, j: sp.Integer(int(A[0][i, j])) + sp.I * sp.Integer(int(A[1][i, j])))


def p0_blocks(name):
    """exact (A, B, C) with piece|_{p=0} = A (x) 1 - B (x) T6 - C (x) T6^T (true scale, /16); None if not invariant."""
    re, im = EX[name]
    blk = {}
    for tcol in range(6):
        for j in range(4):
            vre = np.zeros(NN, np.int64)
            for x in SLICE[tcol]:
                vre[4 * x + j] = 1
            col_re, col_im = re @ vre, im @ vre
            for trow in range(6):
                xs = SLICE[trow]
                ref_re, ref_im = col_re[4 * xs[0]:4 * xs[0] + 4], col_im[4 * xs[0]:4 * xs[0] + 4]
                for x in xs:
                    if not (np.array_equal(col_re[4 * x:4 * x + 4], ref_re) and np.array_equal(col_im[4 * x:4 * x + 4], ref_im)):
                        return None
                blk.setdefault((trow, tcol), [np.zeros((4, 4), np.int64), np.zeros((4, 4), np.int64)])
                blk[(trow, tcol)][0][:, j] = ref_re
                blk[(trow, tcol)][1][:, j] = ref_im
    M24 = sp.zeros(24, 24)
    for (tr, tc), (bre, bim) in blk.items():
        M24[4 * tr:4 * tr + 4, 4 * tc:4 * tc + 4] = sym4((bre, bim)) / 16
    A = M24[0:4, 0:4]
    Bm = -M24[0:4, 4:8]
    Cm = -M24[4:8, 0:4]
    ring = sp.kronecker_product(sp.eye(6), A) - sp.kronecker_product(T6, Bm) - sp.kronecker_product(T6.T, Cm)
    if sp.expand(M24 - ring) != sp.zeros(24, 24):
        return None
    return A, Bm, Cm


I2 = sp.eye(2)
sg = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
TAU = [sym4(I4), sym4(G5), sym4(cscale(G5G0, iI)), sym4(G0)]          # Pauli basis of Alg: 1, tau1 = g5, tau2 = i g5 g0, tau3 = g0
ok(all(sp.expand(TAU[a] * TAU[a] - TAU[0]) == sp.zeros(4, 4) for a in (1, 2, 3))
   and all(sp.expand(TAU[a] * TAU[b] + TAU[b] * TAU[a]) == sp.zeros(4, 4) for a in (1, 2, 3) for b in (1, 2, 3) if a < b)
   and sp.expand(TAU[1] * TAU[2] - sp.I * TAU[3]) == sp.zeros(4, 4)
   and all(sp.expand(TAU[a] - sp.kronecker_product(m, I2)) == sp.zeros(4, 4) for a, m in ((1, sg[2]), (2, -sg[1]), (3, sg[0]))),
   "Pauli basis of Alg: tau1 = g5, tau2 = i g5 g0, tau3 = g0 square to 1, anticommute, tau1 tau2 = i tau3; in the v61 basis "
   "tau = (sigma3, -sigma2, sigma1) (x) 1_2, so Alg = M2(C) (x) 1_spin")


def coords(Mx):
    return [sp.nsimplify(sp.expand((Mx * TAU[a]).trace() / 4)) for a in range(4)]


def from_coords(x):
    return sum((x[a] * TAU[a] for a in range(4)), sp.zeros(4, 4))


BLK = {}
for nm in PIECES:
    res = p0_blocks(nm)
    ok(res is not None, f"{nm}: p = 0 sector invariant and exactly A (x) 1 - B (x) T6 - C (x) T6^-1", ) if nm in ("MASS", "TA_P", "TA_E") else None
    if res is None:
        ok(False, f"{nm}: p = 0 ring form")
    A, Bm, Cm = res
    inalg = all(sp.expand(Mx - from_coords(coords(Mx))) == sp.zeros(4, 4) for Mx in (A, Bm, Cm))
    herm = (sp.expand(Cm - sym4(G5) * Bm.H * sym4(G5)) == sp.zeros(4, 4)) and (sp.expand(sym4(G5) * A.H * sym4(G5) - A) == sp.zeros(4, 4))
    if not (inalg and herm):
        ok(False, f"{nm}: blocks in Alg and g5-Hermitian")
    BLK[nm] = tuple(coords(Mx) for Mx in (A, Bm, Cm))
ok(True, "all 20 pieces: p = 0 sector invariant, exact ring form A (x) 1 - B (x) T6 - C (x) T6^-1, A, B, C in Alg, "
         "C = g5 B^dag g5 and g5 A^dag g5 = A (exact)")
print("   Pauli coordinates (1, g5, i g5 g0, g0) of (A, B, C) per piece:")
for nm in PIECES:
    if any(any(v != 0 for v in blk) for blk in BLK[nm]):
        print(f"     {nm:6s} A={BLK[nm][0]}  B={BLK[nm][1]}  C={BLK[nm][2]}")

# ----------------------------------------------------------------------------- Part C
print("== Part C: reduced norm, the ring lemma and N(B) for every tie ==")
x = sp.symbols("x0:4")
xm = from_coords(x)
xt = from_coords([x[0], -x[1], -x[2], -x[3]])
Nx = x[0] ** 2 - x[1] ** 2 - x[2] ** 2 - x[3] ** 2
ok(sp.expand(xm * xt - Nx * sp.eye(4)) == sp.zeros(4, 4) and sp.expand(xm.det() - Nx ** 2) == 0,
   "for x = x0 + x.tau in Alg (complex x): x x~ = N(x) 1 and det4 x = N(x)^2, N(x) = x0^2 - x1^2 - x2^2 - x3^2")


def Nrm(v):
    return sp.expand(v[0] ** 2 - v[1] ** 2 - v[2] ** 2 - v[3] ** 2)


b = sp.symbols("b0:4")
ok(Nrm([sp.conjugate(b[0]), sp.conjugate(b[1]), -sp.conjugate(b[2]), -sp.conjugate(b[3])]) == sp.expand(sp.conjugate(Nrm(b))),
   "C = g5 B^dag g5 has coordinates (conj b0, conj b1, -conj b2, -conj b3), so N(C) = conj N(B)")
aa, bb, cc_, z = sp.symbols("a0:4"), sp.symbols("B0:4"), sp.symbols("C0:4"), sp.symbols("z")
Pz = sp.Poly(Nrm([z * aa[i] - z ** 2 * bb[i] - cc_[i] for i in range(4)]), z)
ok(Pz.degree() == 4 and sp.expand(Pz.coeff_monomial(z ** 4) - Nrm(bb)) == 0 and sp.expand(Pz.coeff_monomial(1) - Nrm(cc_)) == 0,
   "ring lemma: P(z) = N(zA - z^2 B - C) has degree <= 4, p4 = N(B), p0 = N(C); det4(zA - z^2B - C) = P(z)^2")
# symbolic coefficient family per tie
r_t, k_t, a_, e0, es, ea, w = sp.symbols("r_t kappa_t a e0 e_s e_a w", real=True)
FAM = {}
for t in ("P", "T", "E"):
    cvec = {"MASS": 0, "K_s": 0, "W_s": 0, "K_t": k_t, "W_t": r_t, f"ON_{t}": e0, f"TA_{t}": ea, f"TB_{t}": es}
    Bc = [sp.expand(sum(cv * BLK[nm][1][i] for nm, cv in cvec.items())) for i in range(4)]
    Ac = [sp.expand(a_ * (1 if i == 0 else 0) + e0 * BLK[f"ON_{t}"][0][i]) for i in range(4)]
    FAM[t] = (Ac, Bc)
NB = {t: sp.factor(Nrm(FAM[t][1])) for t in FAM}
NB["1"] = sp.factor(Nrm([sp.expand(r_t * BLK["W_t"][1][i] + k_t * BLK["K_t"][1][i]) for i in range(4)]))
print("   N(B):", {k: str(v) for k, v in NB.items()})
ok(sp.expand(NB["1"] - (r_t ** 2 - k_t ** 2) / 4) == 0, "chi = 1: N(B) = (r_t^2 - kappa_t^2)/4  (P1.3a's alpha_sigma beta_sigma)")
ok(sp.expand(NB["P"] - (r_t ** 2 - k_t ** 2 + es ** 2 + ea ** 2) / 4) == 0, "P-tie: N(B) = (r_t^2 - kappa_t^2 + e_s^2 + e_a^2)/4")
ok(sp.expand(NB["E"] - (r_t ** 2 - k_t ** 2 - es ** 2 - ea ** 2) / 4) == 0, "eps-tie: N(B) = (r_t^2 - kappa_t^2 - e_s^2 - e_a^2)/4")
alp = (r_t - k_t - sp.I * (ea + es)) / 2
bep = (r_t + k_t + sp.I * (ea - es)) / 2
ok(sp.expand(NB["T"] - alp * sp.conjugate(bep)) == 0,
   "T-tie: N(B) = alpha'_+ conj(beta'_+) (P1.3b notation, e_ta = e_a, e_tb = e_s): |N(B)| = |alpha'_+ beta'_+|, the P1.3b criterion")
ok(all(sp.expand(Nrm(FAM[t][0]) - (a_ ** 2 + {"P": e0 ** 2, "T": e0 ** 2, "E": -e0 ** 2}[t])) == 0 for t in FAM),
   "N(A) = a^2 + e0^2 (P, T), a^2 - e0^2 (eps), with e0 = e_on + 3 e_si at p = 0")

# ----------------------------------------------------------------------------- Part D
print("== Part D: C13 on an open source set, every tie ==")
b0 = [sp.expand(BLK["W_t"][1][i] + BLK["K_t"][1][i]) for i in range(4)]      # archived r_t = kappa_t = 1
ok([2 * v for v in b0] == [1, 0, 0, -1] and Nrm(b0) == 0, "archived forward hop 2B0 = 1 - g0 = (1, 0, 0, -1): a null vector of N (single pole at c0)")


def bil(u, v):
    return sp.expand(u[0] * v[0] - u[1] * v[1] - u[2] * v[2] - u[3] * v[3])


dr, dk = sp.symbols("dr dk", real=True)
u_even = [sp.expand(dr * BLK["W_t"][1][i] + dk * BLK["K_t"][1][i]) for i in range(4)]
ok(sp.solve([bil(b0, u_even)], [dr], dict=True) == [{dr: dk}],
   "R-even direction (dr_t, dk_t): <B0, u> = 0  <=>  dr_t = dk_t; then u = dr_t B0 is null and orthogonal to every u' with <B0,u'> = 0")
eps_s, eps_a = sp.symbols("eps_s eps_a", real=True)
for t, want in (("P", "zero"), ("T", "holonomy"), ("E", "zero")):
    u = [sp.expand(eps_s * BLK[f"TB_{t}"][1][i] + eps_a * BLK[f"TA_{t}"][1][i]) for i in range(4)]
    orth, qq = bil(b0, u), Nrm(u)
    if want == "zero":
        ok(orth == 0 and sp.expand(qq - {"P": 1, "E": -1}[t] * (eps_s ** 2 + eps_a ** 2) / 4) == 0,
           f"tie {t}: tied temporal direction u: <B0, u> = 0 identically and N(u) = {'+' if t == 'P' else '-'}(eps_s^2 + eps_a^2)/4, "
           f"a definite form on real coefficients")
    else:
        ok(sp.solve([sp.re(orth), sp.im(orth)], [eps_a], dict=True) == [{eps_a: -eps_s}]
           and sp.expand(qq.subs(eps_a, -eps_s)) == 0,
           "tie T: <B0, u> = 0  <=>  eps_a = -eps_s (the holonomy direction TB - TA); then u is null")
# the open-set argument with scaling y -> lambda y (all invariants homogeneous of degree 2): N(B(lambda y)) =
# (1/4)[ 2 lambda^2 <2B0, du(y)> + lambda^4 q(du(y)) ]; vanishing on an open set => both brackets vanish for all y.
lmb = sp.symbols("lambda")
# all four (1,1) invariants with their own coefficients: R-even s3, s5 (chi = 1 pieces), R-odd tX, tY (tied pieces)
s3, s5, tX, tY = sp.symbols("s3 s5 tX tY", real=True)
DR = sp.symbols("dr3 dr5", real=True)
DK = sp.symbols("dk3 dk5", real=True)
ES = sp.symbols("es_X es_Y", real=True)
EA = sp.symbols("ea_X ea_Y", real=True)
for t in ("P", "E", "T"):
    du = [sp.expand(sum(sv * (DR[j] * BLK["W_t"][1][i] + DK[j] * BLK["K_t"][1][i]) for j, sv in enumerate((s3, s5)))
                    + sum(tv * (ES[j] * BLK[f"TB_{t}"][1][i] + EA[j] * BLK[f"TA_{t}"][1][i]) for j, tv in enumerate((tX, tY))))
          for i in range(4)]
    full = sp.expand(Nrm([b0[i] + lmb ** 2 * du[i] for i in range(4)]))
    c2 = sp.expand(sp.Poly(full, lmb).as_dict().get((2,), 0))
    c4 = sp.expand(sp.Poly(full, lmb).as_dict().get((4,), 0))
    ok(sp.Poly(full, lmb).degree() == 4 and sp.Poly(full, lmb).as_dict().get((0,), 0) == 0,
       f"tie {t}: N(B(lambda y)) = lambda^2 c2(y) + lambda^4 c4(y) (no constant: N(B0) = 0); on an open set both c2 and c4 vanish")
    es_y = tX * ES[0] + tY * ES[1]
    ea_y = tX * EA[0] + tY * EA[1]
    lin_even = sum(sv * (DR[j] - DK[j]) for j, sv in enumerate((s3, s5))) / 2
    if t in ("P", "E"):
        sgn = 1 if t == "P" else -1
        ok(sp.expand(c2 - lin_even) == 0,
           f"tie {t}: c2 = sum_alpha s_alpha (dr_t - dk_t)_alpha / 2: linear independence of s3, s5 (s1.map_spec) forces dr_t = dk_t per alpha")
        c4r = sp.expand(c4.subs({DR[0]: DK[0], DR[1]: DK[1]}))
        ok(sp.expand(c4r - sgn * (es_y ** 2 + ea_y ** 2) / 4) == 0,
           f"tie {t}: then c4 = {'+' if sgn > 0 else '-'}(e_s(y)^2 + e_a(y)^2)/4 with e(y) = sum_beta t_beta eps_beta real: c4 = 0 on an open "
           f"set forces e_s(y) = e_a(y) = 0 there, so eps_s,beta = eps_a,beta = 0 (tX, tY independent): the {t}-tied temporal hop is excluded")
    else:
        ok(sp.expand(c2 - lin_even + sp.I * (ea_y + es_y) / 2) == 0,
           "tie T: c2 = sum_alpha s_alpha (dr_t - dk_t)_alpha/2 - i sum_beta t_beta (eps_a + eps_s)_beta/2: real and imaginary parts and "
           "the independence of s3, s5, tX, tY force dr_t = dk_t and eps_a = -eps_s per invariant")
        ok(sp.expand(c4.subs({DR[0]: DK[0], DR[1]: DK[1], EA[0]: -ES[0], EA[1]: -ES[1]})) == 0,
           "tie T: and then c4 == 0 identically: C13 on an open set  <=>  dr_t = dk_t and eps_a = -eps_s (P1.3b Cor. 1 recovered)")
# the coefficients of P(z) in general (one pair exactly when N(B) = 0 and <A, B> != 0)
bilA = lambda u, v: u[0] * v[0] - u[1] * v[1] - u[2] * v[2] - u[3] * v[3]
ok(sp.expand(Pz.coeff_monomial(z ** 3) + 2 * bilA(aa, bb)) == 0 and sp.expand(Pz.coeff_monomial(z) + 2 * bilA(aa, cc_)) == 0
   and sp.expand(Pz.coeff_monomial(z ** 2) - Nrm(aa) - 2 * bilA(bb, cc_)) == 0,
   "P(z) = N(B) z^4 - 2<A,B> z^3 + (N(A) + 2<B,C>) z^2 - 2<A,C> z + N(C): when N(B) = 0 there is exactly one root pair in C* iff "
   "<A,C> != 0 (then <A,B> = conj<A,C> by g5-Hermiticity), and none (a static ring) iff <A,C> = 0")
Ag = from_coords(aa)
Bg_ = from_coords(bb)
Cg_ = sym4(G5) * Bg_.H * sym4(G5)
Ah = sym4(G5) * Ag.H * sym4(G5)
cA = [sp.expand(v) for v in coords(Ah)]
cC = [sp.expand(v) for v in coords(Cg_)]
ok(sp.expand(bilA(cA, cC) - sp.conjugate(bilA(aa, bb))) == 0,
   "<g5 A^dag g5, g5 B^dag g5> = conj<A, B>: so for g5-Hermitian A (A = g5 A^dag g5) and C = g5 B^dag g5, <A,C> = conj<A,B>, "
   "p1 = conj p3, and the roots pair as z <-> 1/conj(z)")

# ----------------------------------------------------------------------------- Part E
print("== Part E: after C13 (every tie), the propagating pole and the spectra ==")
bq = sp.symbols("b")
A0, A1, A2, A3 = sp.symbols("A0:4")
Bpost = [bq / 2, 0, 0, -bq / 2]
Cpost = [sp.conjugate(bq) / 2, 0, 0, sp.conjugate(bq) / 2]
Ppost = sp.expand(Nrm([z * [A0, A1, A2, A3][i] - z ** 2 * Bpost[i] - Cpost[i] for i in range(4)]))
target = sp.expand(-z * (bq * (A0 + A3) * z ** 2 - (A0 ** 2 - A1 ** 2 - A2 ** 2 - A3 ** 2 + bq * sp.conjugate(bq)) * z
                         + sp.conjugate(bq) * (A0 - A3)))
ok(sp.expand(Ppost - target) == 0,
   "after C13, B = b P-, C = conj(b) P+: P(z) = -z [b(a0+a3) z^2 - (N(A) + |b|^2) z + conj(b)(a0-a3)]: one root pair in C*")
for t, sgn in (("P", 1), ("E", -1)):
    Ac = [sp.expand(a_ + 0 * e0) if i == 0 else e0 * BLK[f"ON_{t}"][0][i] for i in range(4)]
    roots_eq = sp.expand(target.subs({bq: r_t, A0: Ac[0], A1: Ac[1], A2: Ac[2], A3: Ac[3]}) / (-z))
    ok(sp.expand(roots_eq - (r_t * a_ * z ** 2 - (a_ ** 2 + r_t ** 2 + sgn * e0 ** 2) * z + r_t * a_)) == 0,
       f"tie {t} after C13: z + 1/z = (a^2 + r_t^2 {'+' if sgn > 0 else '-'} e0^2)/(a r_t): one real pole pair; "
       f"E is even in the tied source and {'rises' if sgn > 0 else 'falls'} with e0^2; no phase (contrast T: p0 -> p0 + theta)")
P0S = [(2 * n + 1) * math.pi / 6 for n in range(6)]


def spec_closed(t, c, post):
    """closed-form spectrum of h at flat links. c: piece -> Fraction (tied entries summed over sources)."""
    g = lambda nm: float(c.get(nm, 0))
    m, rs, kt, rt = g("MASS"), g("W_s"), g("K_t"), g("W_t")
    eon, esi = g(f"ON_{t}"), g(f"SI_{t}")
    a = m - 3 * rs
    ev = []
    for j, mult in ((1, 3), (2, 3), (3, 1)):
        mu, e = a + 2 * j * rs, eon + (3 - 2 * j) * esi
        pair = [math.hypot(mu, e), -math.hypot(mu, e)] if t == "P" else [e + mu, e - mu]
        ev += pair * (12 * mult)
    e0v = eon + 3 * esi
    for p0 in P0S:
        if post:
            Ep = math.sqrt(a * a + rt * rt - 2 * a * rt * math.cos(p0))
            pair = [math.hypot(Ep, e0v), -math.hypot(Ep, e0v)] if t == "P" else [e0v + Ep, e0v - Ep]
            ev += pair * 2
        else:
            A = sum(float(v) * from_np(BLK[nm][0]) for nm, v in c.items())
            Bm = sum(float(v) * from_np(BLK[nm][1]) for nm, v in c.items())
            Cm = sum(float(v) * from_np(BLK[nm][2]) for nm, v in c.items())
            ev += list(np.linalg.eigvalsh(g5_np @ (A - Bm * np.exp(1j * p0) - Cm * np.exp(-1j * p0))))
    return np.sort(np.array(ev))


TAU_NP = [np.array(m.tolist(), dtype=complex) for m in TAU]


def from_np(cv):
    return sum(complex(cv[a]) * TAU_NP[a] for a in range(4))


def cpt(t, chi1, tt):
    d = dict(zip(CHI1, chi1))
    d.update({f"{nm}_{t}": v for nm, v in zip(TPIECES, tt)})
    return d


C0V = [c0[nm] for nm in CHI1]
PTS = []
for t in ("P", "E"):
    PTS += [(t, f"{t}: archived c0 + C13-compatible tie (TA = TB = 0)", cpt(t, C0V, [Fr(1, 5), Fr(1, 10), 3, 0, 0]), True),
            (t, f"{t}: generic tie (TA, TB != 0)", cpt(t, [Fr(1, 2), Fr(3, 2), Fr(1, 3), 2, 1], [Fr(1, 3), Fr(-1, 4), Fr(2, 5), Fr(1, 2), Fr(1, 7)]), False)]
for t, lbl, c, post in PTS:
    for th_lbl, th in (("flat", theta0), ("pure gauge", theta_pg)):
        hn = GAMMA5 @ X_float(c, th)
        evs = np.linalg.eigvalsh(hn)
        err = np.abs(evs - spec_closed(t, c, post)).max()
        ok(err < 1e-11, f"{lbl}, {th_lbl} links: spectrum == {'closed form' if post else 'static closed form + p=0 ring blocks'} "
                        f"(max diff {err:.1e}); sea {int((evs < 0).sum())}/{int((evs > 0).sum())}")
# eps-tie can move the sea: a static wall crossing at e_j = mu_j (spectral asymmetry), exact sign count via closed form
cE = cpt("E", C0V, [Fr(3), 0, 0, 0, 0])
evs = np.linalg.eigvalsh(GAMMA5 @ X_float(cE, theta0))
ok(int((evs < 0).sum()) != 96 and np.abs(evs - spec_closed("E", cE, True)).max() < 1e-11,
   f"eps-tie, e_on = 3 > every |mu_j| and the p = 0 gap: sea {int((evs < 0).sum())}/{int((evs > 0).sum())} != 96/96 "
   "(the eps on-site insertion is h-form 1: it shifts levels; the P- and T-ties keep the spectrum symmetric)")

# ----------------------------------------------------------------------------- Part F
print("== Part F: exact finite-ring cross-check of the criterion, and the BC = CB = 0 conjecture ==")


def red2(cv):
    """2x2 reduced matrix (first tensor factor of the v61 basis) of the Alg element with coordinates cv."""
    Mx = from_coords(cv)
    m2 = Mx[0::2, 0::2]
    assert sp.expand(sp.kronecker_product(m2, I2) - Mx) == sp.zeros(4, 4)
    return m2


def to_fmpq_real(Mc):
    n = Mc.shape[0]
    rows = []
    for i in range(2 * n):
        row = []
        for j in range(2 * n):
            zc = Mc[i % n, j % n]
            re_, im_ = sp.re(zc), sp.im(zc)
            row.append(re_ if (i < n) == (j < n) else (-im_ if i < n else im_))
        rows.append([flint.fmpq(int(sp.fraction(v)[0]), int(sp.fraction(v)[1])) for v in row])
    return flint.fmpq_mat(rows)


def hankel_ranks(c):
    A2 = red2([sum(v * BLK[nm][0][i] for nm, v in c.items()) for i in range(4)])
    B2 = red2([sum(v * BLK[nm][1][i] for nm, v in c.items()) for i in range(4)])
    C2 = red2([sum(v * BLK[nm][2][i] for nm, v in c.items()) for i in range(4)])
    X12 = sp.kronecker_product(sp.eye(6), A2) - sp.kronecker_product(T6, B2) - sp.kronecker_product(T6.T, C2)
    Xi = to_fmpq_real(X12).inv()
    n = 12

    def G(t):
        return [[(Xi[2 * t + i, j], Xi[n + 2 * t + i, j]) for j in range(2)] for i in range(2)]

    ranks = []
    for t0 in (1, 2, 3):
        H = [[None] * 4 for _ in range(4)]
        for bi in range(2):
            for bj in range(2):
                Gt = G(t0 + bi + bj)
                for i in range(2):
                    for j in range(2):
                        H[2 * bi + i][2 * bj + j] = Gt[i][j]
        rows = [[H[i % 4][j % 4][0] if (i < 4) == (j < 4) else (-H[i % 4][j % 4][1] if i < 4 else H[i % 4][j % 4][1])
                 for j in range(8)] for i in range(8)]
        ranks.append(flint.fmpq_mat(rows).rank() // 2)
    nb = sp.expand(Nrm([sum(v * BLK[nm][1][i] for nm, v in c.items()) for i in range(4)]))
    return ranks, nb


FPTS = [("P", "P: archived c0 + C13-compatible tie", PTS[0][2]), ("P", "P: generic tie", PTS[1][2]),
        ("E", "eps: archived c0 + C13-compatible tie", PTS[2][2]), ("E", "eps: generic tie", PTS[3][2]),
        ("P", "P: N(B) = 0 off the open-set family (r_t = 1, kappa_t = 3, e_a = e_s = 2)", cpt("P", [Fr(2), 0, 0, Fr(3), Fr(1)], [Fr(1, 2), 0, 0, Fr(2), Fr(2)])),
        ("E", "eps: N(B) = 0 off the open-set family (r_t = 5, e_s = 4, kappa_t = 3)", cpt("E", [Fr(2), 0, 0, Fr(3), Fr(5)], [Fr(1, 2), 0, 0, 0, Fr(4)])),
        ("T", "T: P1.3b point G2 (C13-compatible)", cpt("T", C0V, [Fr(1, 5), Fr(1, 10), 3, Fr(-1, 3), Fr(1, 3)])),
        ("T", "T: P1.3b point G1 (generic)", cpt("T", [Fr(1, 2), Fr(3, 2), Fr(1, 3), 2, 1], [Fr(1, 3), Fr(-1, 4), Fr(2, 5), Fr(1, 2), Fr(1, 7)]))]
for t, lbl, c in FPTS:
    ranks, nb = hankel_ranks({k: sp.Rational(v.numerator, v.denominator) for k, v in c.items()})
    want = 2 if nb == 0 else 4
    ok(all(r == want for r in ranks), f"{lbl}: N(B) = {nb}; exact block-Hankel ranks of G(t), t = 1..5 (2x2 reduced): {ranks} "
                                      f"({'one' if want == 2 else 'two'} exponential pair{'s' if want == 4 else ''})")
for idx in (4, 5):
    c = {k: sp.Rational(v.numerator, v.denominator) for k, v in FPTS[idx][2].items()}
    B2 = from_coords([sum(v * BLK[nm][1][i] for nm, v in c.items()) for i in range(4)])
    C2 = from_coords([sum(v * BLK[nm][2][i] for nm, v in c.items()) for i in range(4)])
    ok(sp.expand(B2 * C2) != sp.zeros(4, 4) and sp.expand(C2 * B2) != sp.zeros(4, 4),
       f"the RESUME conjecture 'single pole iff BC = CB = 0' is FALSE as stated: at '{FPTS[idx][1]}', BC != 0 and CB != 0, yet the "
       "propagator has one exponential pair (ranks 2). The criterion is N(B) = 0; BC = CB = 0 holds after C13 on an open set")
bv = sp.symbols("v0:4")
Bg = from_coords(bv)
Cg = from_coords([sp.conjugate(bv[0]), sp.conjugate(bv[1]), -sp.conjugate(bv[2]), -sp.conjugate(bv[3])])
ok(sp.expand(sym4(G5) * Bg.H * sym4(G5) - Cg) == sp.zeros(4, 4),
   "g5 B^dag g5 in Pauli coordinates = (conj b0, conj b1, -conj b2, -conj b3) (matrix identity): when C = B~ (e.g. e_s = 0 in the "
   "P-tie) BC = N(B), so BC = 0 is automatic there; the counterexamples above have both tied temporal coefficients non-zero")

print(f"\nP1.3c certificate: {N_OK} checks passed.")
