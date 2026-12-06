#!/usr/bin/env python3
"""P1.3d (lane s1): free reflection positivity + single vacuum pole on the archived reflected (r, M, c_t) family.

Question (LEAD DIRECTIVE 2026-12-04 16:20, item 3; s1 RESUME HERE): what do v61's c_t and r_t multiply, and exactly which
coefficient set does "free OS positivity (v61 section 10 `free_OS_region`) + single vacuum pole (MAP_SPEC C13, P1.3a)"
select?  Does the pair fix C12 (the overall coupling normalisation)?

Part A  identification.  v61's `free_OS_region` condition and the archived kernel family it comes from
        (research_archive/urt_anisotropic_overlap_os_region.py: X_s(w) = (r_t-M) - r_t cos w + i s c_t sin w;
        temporal_branch_roots(temporal_kinetic, temporal_wilson, overlap_height)) are read from the archived files
        (imported, not copied).  The P1.3a five-coefficient family X(c), c = (m, ks, rs, kt, rt), is rebuilt exactly on the
        archived v61 lattice.  Exact: on the p = 0, g0 = s sector X(c) is the ring a - alpha_s T6 - beta_s T6^-1, and its
        symbol is the archived X_s(w) with c_t = kt, r_t = rt, M = rt - a (a = m - 3 rs).  Float: X(c)^dag X(c) has exactly the
        archived Q_p(cos w) spectrum at anisotropic points (kt != rt); c0 = (3R+1-M, 1, R, 1, 1) reproduces v61's
        wilson_operator_from_links - M.  So c_t is the temporal kinetic coefficient kt, and v61 sits at c_t = r_t = 1.
Part B  the intersection.  O = archived free OS region, S = single-pole locus N(B) = (rt^2 - kt^2)/4 = 0 (P1.3a, P1.3c).
        Symbolic: Q_0((z + 1/z)/2) z^2 = (a z - alpha z^2 - beta)(a z - alpha - beta z^2), so the polar radicand's branch
        points are the Wilson poles, its x^2 coefficient is 4 N(B), and its discriminant is 4 c_t^2 (a^2 + c_t^2 - r_t^2)
        (the archived reality condition).  The temporal hops (r_t -/+ c_t g0)/2 have eigenvalues (r_t -/+ c_t)/2, so
        S cap {r_t > 0} is exactly the boundary of the archived Wilson RP cone |c_t| <= r_t.  On S with c_t > 0: M <= r_t and R_p = c_t^2 A^2 >= 0 identically; the cut is
        semi-infinite from cosh E* = (a^2 + r_t^2)/(2 a r_t), E* = ln(r_t/a) = the Wilson single-pole energy.
        Exact census on a rational grid: O and a finite single pole <=> c_t = r_t > 0 and 0 < M < r_t.
        At v61's (r_t, M) = (1, M_EXACT) the c_t-section of O is [sqrt(2M - M^2), 1] (v61's surviving clock interval) and S
        meets it only at c_t = 1: the pair selects v61's declared clock normalisation c_t = 1 ("new_input": True in
        v61) and, through the archived cone relation d = c_t^2/2, a = 1 - c_t^2/2, the face-democracy point a = d = 1/2.
        The archived inherited metric c_t = 2/sqrt5 is OS-repairable but has N(B) = 1/20 != 0 (branch points 3/2, 7/2).
Part C  C12.  For the R-even (1,1) join c(y) = c0 + s3(y) d3 + s5(y) d5 (P1.2a; s_alpha = |P_alpha y|^2 >= 0, independent),
        "O and a finite single pole at every y" is the polyhedral cone K = {dkt = drt, da >= 0, drt >= da} per alpha.
        K is closed under d -> lambda d (lambda > 0), and s(sqrt(lambda) y) = lambda s(y): the coupling scale is the source
        scale.  On a bounded source domain c0 is relatively interior (margins 1 - M and M), so the admissible set contains a
        relatively open neighbourhood of 0 in the C13 subspace.  Either way no coupling normalisation is isolated: the pair
        does NOT fix C12.

Exits non-zero on any failure.  numpy + sympy + python-flint.  No fitted or measured inputs; no random matrices.
"""
from __future__ import annotations

import importlib.util
import inspect
import itertools
import json
import math
import sys
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np
import sympy as sp
import flint

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
V61_REL = "research_archive/2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py"
OSR_REL = "research_archive/urt_anisotropic_overlap_os_region.py"
OSJ_REL = "research_archive/urt_anisotropic_overlap_os_region_results.json"


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, REPO / rel)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


v61 = load("v61_s1_p13d", V61_REL)
osr = load("osr_s1_p13d", OSR_REL)

N_OK = 0


def ok(cond, msg):
    global N_OK
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)
    N_OK += 1
    print("ok  :", msg)


def nospace(s):
    return "".join(s.split())


# ============================================================================= Part A
print("== Part A: what v61's c_t, r_t and M multiply ==")
front = v61.regulator_frontier()
fos = front["free_OS_region"]
ok(fos["condition"] == "0<c_t<=r_t and 0<M<=r_t-sqrt(r_t^2-c_t^2), with the full spatial discriminant nonnegative"
   and fos["status"] == "E", "v61 regulator_frontier()['free_OS_region']: 0<c_t<=r_t, 0<M<=r_t-sqrt(r_t^2-c_t^2), R_p >= 0 (status E)")
doc = nospace(osr.__doc__)
ok("X_s(w)=(r_t-M)-r_tcos(w)+isc_tsin(w)" in doc, "archived OS-region kernel (p = 0, g0 = s): X_s(w) = (r_t - M) - r_t cos w + i s c_t sin w")
ok("Q_p(x)=S^2+(A-r_tCx)^2+c_t^2C^2(1-x^2)" in doc and "A=r_sB+r_t-M" in doc and "R_p=c_t^2A^2-(r_t^2-c_t^2)(S^2+c_t^2C^2)" in doc,
   "archived general radicand Q_p(x) = S^2 + (A - r_t C x)^2 + c_t^2 C^2 (1 - x^2), A = r_s B + r_t - M; discriminant sign R_p")
ok(list(inspect.signature(osr.temporal_branch_roots).parameters) == ["temporal_kinetic", "temporal_wilson", "overlap_height"],
   "archived temporal_branch_roots(temporal_kinetic, temporal_wilson, overlap_height): c_t is NAMED the temporal kinetic coefficient")
osj = json.loads((REPO / OSJ_REL).read_text())
ok(osj["selection_verdict"]["time_aspect_selected_by_OS_alone"] is False and osj["observational_targets_used"] is False,
   "archived results JSON: 'time_aspect_selected_by_OS_alone' = false; no observational targets")

# --- exact rebuild of the P1.3a five pieces on the archived lattice (same rules as P1.3a's certificate)
gam_np, g5_np = v61.gamma_matrices()


def gint(mat):
    re, im = np.rint(mat.real).astype(np.int64), np.rint(mat.imag).astype(np.int64)
    if np.abs(mat - (re + 1j * im)).max() != 0:
        raise SystemExit("FAIL: gamma matrix entries are not Gaussian integers")
    return re, im


GAM = [gint(g) for g in gam_np]
I4 = (np.eye(4, dtype=np.int64), np.zeros((4, 4), np.int64))
R, M = Fr(v61.R_EXACT), Fr(v61.M_EXACT)
SITES, DIRS, IDX = v61.SITES, v61.DIRECTIONS, v61.SITE_INDEX
ns, nd = len(SITES), len(DIRS)
NN = 4 * ns
ok((ns, nd, v61.NT, v61.NS) == (48, 11, 6, 2), "archived lattice: 48 sites (6 x 2^3), 3 spatial + 8 temporal half-cube directions")
PIECES = ("MASS", "K_s", "W_s", "K_t", "W_t")


def piece_blocks(name, d):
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


EX = {nm: build_exact(nm) for nm in PIECES}


def X_float(c):
    return sum(float(cv) * (EX[nm][0] + 1j * EX[nm][1]) for cv, nm in zip(c, PIECES)) / 16.0


c0 = (3 * R + 1 - M, Fr(1), R, Fr(1), Fr(1))          # archived point (m, ks, rs, kt, rt)
arch = v61.wilson_operator_from_links(np.ones((ns, nd), dtype=complex)) - float(M) * np.eye(NN)
ok(np.abs(X_float(c0) - arch).max() < 1e-13,
   "c0 = (3R+1-M, 1, R, 1, 1) reproduces v61 wilson_operator_from_links - M at flat links: the archived v61 operator is kt = rt = 1")

T6 = sp.zeros(6, 6)
for t in range(6):
    T6[t, (t + 1) % 6] = -1 if t == 5 else 1
SLICE = [[x for x, s in enumerate(SITES) if s[0] == t] for t in range(6)]


def sector_matrix(c, sigma):
    """exact 6x6 matrix of X(c) on span{U_t (x) v_sigma} (g0 v_sigma = sigma v_sigma), with an exact invariance check."""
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
            val = Fr(e_re) / 256
            Msig[tp, t] = sp.Rational(val.numerator, val.denominator)
            recon = recon + U[tp] * val * 16
        if any(col_re[i] != recon[i] for i in range(NN)) or any(col_im[i] != 0 for i in range(NN)):
            return None
    return Msig


ok(np.array_equal(GAM[0][0] @ np.array([1, 0, 1, 0]), np.array([1, 0, 1, 0])) and not GAM[0][1].any(),
   "g0 eigenvectors v_+ = (1,0,1,0), v_- = (1,0,-1,0)")


def pt(ct, rt, Mh, rs, ks=Fr(1)):
    """coefficient vector (m, ks, rs, kt, rt) for clock c_t = kt, temporal Wilson rt, height Mh: a = rt - Mh, m = a + 3 rs."""
    return (rt - Mh + 3 * rs, ks, rs, ct, rt)


ANISO = [("A", pt(Fr(2, 3), Fr(1), Fr(1, 2), Fr(1, 3))),
         ("B", pt(Fr(1, 2), Fr(3, 2), Fr(1, 4), Fr(1, 2), Fr(2))),
         ("D", pt(Fr(3, 4), Fr(1), Fr(2, 5), Fr(7, 6))),
         ("c0 (v61)", c0)]
for lbl, c in ANISO:
    m, ks, rs, kt, rt = (sp.Rational(v.numerator, v.denominator) for v in c)
    for sigma in (1, -1):
        Ms = sector_matrix(c, sigma)
        al, be = (rt - sigma * kt) / 2, (rt + sigma * kt) / 2
        ok(Ms is not None and Ms == (m - 3 * rs) * sp.eye(6) - al * T6 - be * T6.T,
           f"point {lbl}, g0 = {sigma:+d}: p = 0 sector of X(c) is exactly a - alpha T6 - beta T6^-1, a = m - 3rs, "
           f"alpha = (rt - s kt)/2, beta = (rt + s kt)/2 (exact)")

# T6 eigenvectors (zeta^t), eigenvalue zeta, for every root of zeta^6 = -1, i.e. zeta = e^{iw}, w = (2n+1) pi/6
zeta = sp.Symbol("zeta")
vec = sp.Matrix([zeta ** t for t in range(6)])
resid = [sp.rem(sp.expand(e), zeta ** 6 + 1, zeta) for e in (T6 * vec - zeta * vec)]
ok(all(r_ == 0 for r_ in resid) and sp.Poly(zeta ** 6 + 1, zeta).degree() == 6,
   "T6 (zeta^t)_t = zeta (zeta^t)_t modulo zeta^6 + 1 (exact): T6 <-> e^(iw) on the 6 antiperiodic Matsubara momenta w = (2n+1)pi/6")
a_s, kt_s, rt_s, w_s = sp.symbols("a k_t r_t w", real=True)
for s in (1, -1):
    al, be = (rt_s - s * kt_s) / 2, (rt_s + s * kt_s) / 2
    sym = a_s - al * sp.exp(sp.I * w_s) - be * sp.exp(-sp.I * w_s)
    arch_sym = (rt_s - (rt_s - a_s)) - rt_s * sp.cos(w_s) + sp.I * s * kt_s * sp.sin(w_s)     # (r_t - M) with M = r_t - a
    ok(sp.simplify((sym - arch_sym).rewrite(sp.cos)) == 0,
       f"g0 = {s:+d}: symbol a - alpha e^(iw) - beta e^(-iw) == archived X_s(w) with c_t = kt, r_t = rt, M = rt - a (symbolic)")


def Q_arch(p, x, ct, rt, Mh, rs):
    """the archived radicand Q_p(x), A = r_s B + r_t - M, with S^2, B, C from the archived formulas."""
    S2 = sum(math.sin(pi_) ** 2 for pi_ in p)
    B = sum(1 - math.cos(pi_) for pi_ in p)
    C = math.prod(math.cos(pi_ / 2) for pi_ in p)
    A = rs * B + rt - Mh
    return S2 + (A - rt * C * x) ** 2 + ct * ct * C * C * (1 - x * x)


for lbl, c in ANISO:
    m, ks, rs, kt, rt = (float(v) for v in c)
    Mh = rt - (m - 3 * rs)
    X = X_float(c)
    ev = np.sort(np.linalg.eigvalsh(X.conj().T @ X))
    pred = []
    for p in itertools.product((0.0, math.pi), repeat=3):
        for n in range(6):
            pred += [Q_arch(p, math.cos((2 * n + 1) * math.pi / 6), kt, rt, Mh, rs)] * 4
    err = np.abs(ev - np.sort(pred)).max()
    ok(err < 1e-10, f"point {lbl} (kt = {kt:.4g}, rt = {rt:.4g}): spectrum of X(c)^dag X(c) (192) == archived Q_p(cos w) with "
                    f"c_t = kt, M = rt - a, over 8 spatial x 6 Matsubara momenta x 4 spins (max diff {err:.1e})")

# ============================================================================= Part B
print("== Part B: O (free OS region) cap S (single pole) ==")
ct, rt, Mh, A_, S2_, C_, a_ = sp.symbols("c_t r_t M A S2 C a", positive=True)
z, x = sp.symbols("z x")
ok(sp.simplify((rt - sp.sqrt(rt ** 2 - ct ** 2)).subs(ct, rt) - rt) == 0, "on c_t = r_t the archived height bound r_t - sqrt(r_t^2 - c_t^2) is r_t")
Rp = ct ** 2 * A_ ** 2 - (rt ** 2 - ct ** 2) * (S2_ + ct ** 2 * C_ ** 2)
ok(sp.expand(Rp.subs(ct, rt) - rt ** 2 * A_ ** 2) == 0, "on c_t = r_t the archived spatial discriminant is R_p = c_t^2 A^2 >= 0 identically (every p)")
for s in (1, -1):
    al, be = (rt - s * ct) / 2, (rt + s * ct) / 2
    Q0 = (a_ - rt * x) ** 2 + ct ** 2 * (1 - x ** 2)
    lhs = sp.expand(Q0.subs(x, (z + 1 / z) / 2) * z ** 2)
    rhs = sp.expand((a_ * z - al * z ** 2 - be) * (a_ * z - al - be * z ** 2))
    ok(sp.simplify(lhs - rhs) == 0, f"g0 = {s:+d}: Q_0((z + 1/z)/2) z^2 = (a z - alpha z^2 - beta)(a z - alpha - beta z^2): radicand zeros = Wilson poles (symbolic)")
    ok(sp.expand(sp.Poly(Q0, x).coeff_monomial(x ** 2) - 4 * al * be) == 0,
       f"g0 = {s:+d}: x^2-coefficient of Q_0 = r_t^2 - c_t^2 = 4 alpha beta = 4 N(B) (P1.3c's reduced norm, chi = 1)")
Q0 = sp.Poly((a_ - rt * x) ** 2 + ct ** 2 * (1 - x ** 2), x)
ok(sp.expand(Q0.discriminant() - 4 * ct ** 2 * (a_ ** 2 + ct ** 2 - rt ** 2)) == 0,
   "discriminant of Q_0 = 4 c_t^2 (a^2 + c_t^2 - r_t^2): real branch points <=> (r_t - M)^2 + c_t^2 - r_t^2 >= 0 (the archived condition)")
Q0b = sp.expand(((a_ - rt * x) ** 2 + ct ** 2 * (1 - x ** 2)).subs(ct, rt))
ok(sp.expand(Q0b - (a_ ** 2 + rt ** 2 - 2 * a_ * rt * x)) == 0, "on c_t = r_t: Q_0(x) = a^2 + r_t^2 - 2 a r_t x is LINEAR (one branch point; the cut is semi-infinite)")
g0s = sp.Matrix(GAM[0][0].tolist()) + sp.I * sp.Matrix(GAM[0][1].tolist())
lam_ = sp.Symbol("lam")
for sgn, nm in ((1, "forward"), (-1, "backward")):
    hop = (rt * sp.eye(4) - sgn * ct * g0s) / 2          # minus the temporal hop block at p = 0 (X = a - B T - C T^-1)
    cp = sp.factor(hop.charpoly(lam_).as_expr())
    ok(sp.expand(cp - (lam_ - (rt - ct) / 2) ** 2 * (lam_ - (rt + ct) / 2) ** 2) == 0
       and sp.expand(hop.det() - ((rt ** 2 - ct ** 2) / 4) ** 2) == 0,
       f"{nm} temporal hop (r_t -/+ c_t g0)/2 has eigenvalues (r_t - c_t)/2, (r_t + c_t)/2 (x2) and det = N(B)^2: it is >= 0 iff |c_t| <= r_t "
       f"(the archived Wilson RP cone), and S cap {{r_t > 0}} = {{|c_t| = r_t > 0}} is exactly that cone's boundary (rank-2 hop)")
xstar = (a_ ** 2 + rt ** 2) / (2 * a_ * rt)
ok(sp.simplify(sp.cosh(sp.log(rt / a_)).rewrite(sp.exp) - xstar) == 0,
   "its branch point cosh E* = (a^2 + r_t^2)/(2 a r_t) has E* = ln(r_t/a): the Wilson kernel's single-pole energy (P1.3a (iv))")

# exact census of O cap S on a rational grid
LAT_P = list(itertools.product((0, 1), repeat=3))          # p_i in {0, pi}: S^2 = 0, B = 2j, C = [p = 0]


def in_O(ct, rt, Mh, rs):
    """archived free OS region, exact (sqrt removed by squaring), with R_p >= 0 at the 8 lattice momenta."""
    if not (0 < ct <= rt and 0 < Mh):
        return False
    if not (rt - Mh >= 0 and rt * rt - ct * ct <= (rt - Mh) ** 2):
        return False
    for p in LAT_P:
        j = sum(p)
        Cp = 1 if j == 0 else 0
        A = rs * 2 * j + rt - Mh
        if ct * ct * A * A - (rt * rt - ct * ct) * (0 + ct * ct * Cp * Cp) < 0:
            return False
    return True


def single_pole_finite(ct, rt, Mh):
    """P1.3a criterion executed on the 6x6 ring, both g0 sectors: Hankel determinants vanish and g(1..5) are all non-zero."""
    a = rt - Mh
    for sigma in (1, -1):
        al, be = (rt - sigma * ct) / 2, (rt + sigma * ct) / 2
        Xs = sp.Rational(a) * sp.eye(6) - sp.Rational(al) * T6 - sp.Rational(be) * T6.T
        if Xs.det() == 0:
            return False
        G = Xs.inv()
        g = [G[t, 0] for t in range(6)]
        if any(g[t] * g[t + 2] - g[t + 1] ** 2 != 0 for t in (1, 2, 3)) or any(gi == 0 for gi in g[1:]):
            return False
    return True


CT = [Fr(-1), Fr(-1, 2), Fr(1, 3), Fr(1, 2), Fr(2, 3), Fr(1), Fr(3, 2)]
RT = [Fr(1, 2), Fr(1), Fr(3, 2)]
MH = [Fr(-1, 4), Fr(1, 5), Fr(1, 2), Fr(1), Fr(5, 4), Fr(2)]
n_both = n_O_only = n_S_only = 0
census_ok = True
for c_, r_, m_ in itertools.product(CT, RT, MH):
    o, s_ = in_O(c_, r_, m_, Fr(7, 6)), single_pole_finite(c_, r_, m_)
    pred = (c_ == r_ and r_ > 0 and 0 < m_ < r_)
    census_ok &= ((o and s_) == pred)
    n_both += o and s_
    n_O_only += o and not s_
    n_S_only += s_ and not o
ok(census_ok, f"exact grid census ({len(CT) * len(RT) * len(MH)} points): [O and finite single pole] <=> [c_t = r_t > 0 and 0 < M < r_t] "
              f"({n_both} points; O alone also admits {n_O_only} two-pole points, a finite single pole alone {n_S_only} non-OS points)")
ok(n_O_only > 0 and n_S_only > 0, "neither condition alone selects: O has c_t < r_t points, S has c_t = -r_t or M > r_t points")
ok(not single_pole_finite(Fr(1), Fr(1), Fr(1)) and in_O(Fr(1), Fr(1), Fr(1), Fr(7, 6)),
   "endpoint M = r_t (a = 0) is in O but the pole is at infinite energy (g(t) is a contact term): degenerate")

# v61's numbers
c2min = 2 * M - M * M
cmin = flint.arb(flint.fmpq(c2min.numerator, c2min.denominator)).sqrt()
ci = front["reflected_anisotropic_family"]["clock_interval"]
ok(abs(ci[0] - float(cmin.mid())) < 1e-15 and ci[1] == 1.0 and cmin < 1,
   f"v61 clock_interval = [sqrt(2M - M^2), 1] = [{cmin.str(12)}, 1] (arb): non-degenerate, so OS alone does not select c_t")
ok(Fr(v61.C_MIN_RATIONAL_LOWER) ** 2 < c2min < 1, "v61's C_MIN_RATIONAL_LOWER^2 < 2M - M^2 < 1 (exact)")
GRID_C = [Fr(v61.C_MIN_RATIONAL_LOWER) - Fr(1, 10 ** 6), Fr(v61.C_MIN_RATIONAL_LOWER), Fr(98, 100), Fr(99, 100), Fr(999, 1000), Fr(1)]
ok(all(in_O(c_, Fr(1), M, R) == (c_ * c_ >= c2min) for c_ in GRID_C),
   "at (r_t, M) = (1, M_EXACT): c_t in O <=> c_t^2 >= 2M - M^2 on an exact grid across the lower end")
ok(all(single_pole_finite(c_, Fr(1), M) == (c_ == 1) for c_ in GRID_C) and in_O(Fr(1), Fr(1), M, R) and single_pole_finite(Fr(1), Fr(1), M),
   "at (r_t, M) = (1, M_EXACT): S meets the OS clock interval only at c_t = 1 (exact): the pair SELECTS c_t = 1")
fin = v61.finite_transfer_regulator_certificate()
prem = fin["selection_premise"]
ok(prem["clock_normalization"] == "c_t=1" and prem["new_input"] is True,
   "v61 finite_transfer_regulator_certificate(): c_t = 1 is recorded as a declared selection premise ('new_input': True)")
rep = v61.triangular_gauge_repair_certificate()["repair"]
ok(rep["weights"] == "d=c_t^2/2, a=1-c_t^2/2" and rep["cone"] == "c_t tau=1" and (Fr(1) ** 2 / 2, 1 - Fr(1) ** 2 / 2) == (Fr(1, 2), Fr(1, 2))
   and prem["face_democracy"].startswith("a=d=1/2"),
   "archived cone relation d = c_t^2/2, a = 1 - c_t^2/2 at c_t = 1 gives a = d = 1/2: v61's face-democracy point follows too")
E0 = -(flint.arb(flint.fmpq((1 - M).numerator, (1 - M).denominator)).log())
roots = osr.temporal_branch_roots(1.0, 1.0, float(M))
ok(len(roots) == 1 and abs(float(roots[0].real) - float(E0.cosh().mid())) < 1e-12,
   f"archived temporal_branch_roots(1, 1, M_EXACT) has ONE root = cosh E0, E0 = -ln(1 - M) = {E0.str(13)} (arb)")
roots_inh = np.sort(osr.temporal_branch_roots(2 / math.sqrt(5), 1.0, 0.5).real)
Qinh = lambda xx: (Fr(1, 2) - xx) ** 2 + Fr(4, 5) * (1 - xx * xx)
ok(np.allclose(roots_inh, [1.5, 3.5], atol=1e-12) and Qinh(Fr(3, 2)) == 0 and Qinh(Fr(7, 2)) == 0 and (1 - Fr(4, 5)) / 4 == Fr(1, 20),
   "inherited metric c_t = 2/sqrt5, M = 1/2: OS-repaired (archived) but two branch points 3/2, 7/2 (exact) and N(B) = 1/20 != 0: fails C13")

# ============================================================================= Part C
print("== Part C: C12, the coupling normalisation ==")


def admissible(c):
    m, ks, rs, kt, rt = c
    return in_O(kt, rt, rt - (m - 3 * rs), rs) and kt == rt and 0 < m - 3 * rs < rt     # O and finite single pole (Part B census)


def cone_K(d):
    dm, dks, drs, dkt, drt = d
    da = dm - 3 * drs
    return dkt == drt and da >= 0 and drt - da >= 0


def join(c, d3, d5, s3, s5):
    return tuple(c[i] + s3 * d3[i] + s5 * d5[i] for i in range(5))


GRID = [Fr(0), Fr(1, 7), Fr(1), Fr(5), Fr(10 ** 6)]
D_IN = [(Fr(1), Fr(-2), Fr(0), Fr(2), Fr(2)), (Fr(3), Fr(0), Fr(1), Fr(1, 2), Fr(1, 2)), (Fr(0), Fr(7), Fr(0), Fr(0), Fr(0)),
        (Fr(1, 2), Fr(0), Fr(-1, 6), Fr(1), Fr(1)), (Fr(-3), Fr(0), Fr(-1), Fr(1), Fr(1))]
D_OUT = [(Fr(0), Fr(0), Fr(0), Fr(1), Fr(0)), (Fr(-1), Fr(0), Fr(0), Fr(0), Fr(0)), (Fr(2), Fr(0), Fr(0), Fr(1), Fr(1)),
         (Fr(0), Fr(0), Fr(-1), Fr(0), Fr(0))]
ok(admissible(c0), "archived point c0 is admissible (c_t = r_t = 1, 0 < M_EXACT < 1)")
for d3 in D_IN:
    for d5 in D_IN:
        ok(cone_K(d3) and cone_K(d5) and all(admissible(join(c0, d3, d5, s3, s5)) for s3 in GRID for s5 in GRID),
           f"K-directions d3 = {tuple(map(str, d3))}, d5 = {tuple(map(str, d5))}: the join is admissible on the (s3, s5) grid up to 10^6")
for d in D_OUT:
    bad = [s for s in GRID if not admissible(join(c0, d, (Fr(0),) * 5, s, Fr(0)))]
    ok(not cone_K(d) and len(bad) > 0, f"non-K direction {tuple(map(str, d))}: the join leaves O cap S at s3 = {bad[0]}")
def cone_P13a(d):
    """P1.3a Cor. 2 cone: K plus the static-sector conditions mu_j > 0 (gap / one species), which are not RP conditions."""
    da = d[0] - 3 * d[2]
    return cone_K(d) and da + 2 * d[2] >= 0 and da + 6 * d[2] >= 0


d_rs = (Fr(-3), Fr(0), Fr(-1), Fr(1), Fr(1))
ok(cone_K(d_rs) and not cone_P13a(d_rs) and all(cone_P13a(d) <= cone_K(d) for d in D_IN + D_OUT),
   "P1.3a's chamber cone = K cap {da + 2drs >= 0, da + 6drs >= 0} (mu_j > 0 is a gap/species condition, not RP): (-3,0,-1,1,1) is in K only")
LAM = [Fr(1, 1000), Fr(1, 7), Fr(3), Fr(10 ** 6)]
ok(all(cone_K(tuple(l * v for v in d)) for d in D_IN for l in LAM), "K is a cone: d in K => lambda d in K for every sampled lambda > 0 (exact)")
yv = sp.Matrix(sp.symbols("y0:3"))
Pm = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"P{min(i, j)}{max(i, j)}"))
lam = sp.Symbol("lambda", positive=True)
sfun = lambda v: (v.T * Pm * v)[0, 0]
ok(sp.expand(sfun(sp.sqrt(lam) * yv) - lam * sfun(yv)) == 0,
   "s(sqrt(lambda) y) = lambda s(y) for a (1,1)-homogeneous source form (symbolic): lambda d at y is d at sqrt(lambda) y")
a0, M0 = 1 - M, M
ok(a0 > 0 and M0 > 0, f"c0 is relatively interior in the C13 subspace: margins a0 = 1 - M = {float(a0):.6f} > 0 and M = {float(M0):.6f} > 0 (exact)")
D_SIGNED = [(Fr(-1), Fr(0), Fr(0), Fr(1), Fr(1)), (Fr(1), Fr(5), Fr(0), Fr(-2), Fr(-2)), (Fr(0), Fr(0), Fr(1), Fr(-1), Fr(-1))]
box_ok = True
for d3 in D_SIGNED:
    for d5 in D_SIGNED:
        da = [d3[0] - 3 * d3[2], d5[0] - 3 * d5[2]]
        dM = [d3[4] - da[0], d5[4] - da[1]]
        lam_d = min(a0 / (abs(da[0]) + abs(da[1]) + 1), M0 / (abs(dM[0]) + abs(dM[1]) + 1)) / 2
        e3, e5 = tuple(lam_d * v for v in d3), tuple(lam_d * v for v in d5)
        box_ok &= all(admissible(join(c0, e3, e5, s3, s5)) for s3 in (Fr(0), Fr(1)) for s5 in (Fr(0), Fr(1)))
ok(box_ok and not any(cone_K(d) for d in D_SIGNED),
   "bounded source domain [0,1]^2: sign-indefinite C13 directions (not in K) are admissible once scaled below the margins "
   "(corners suffice: affine in s): a relatively open neighbourhood of 0, no isolated normalisation")

print(f"\nP1.3d certificate: {N_OK} checks passed.")
print("Proved: c_t = kt (temporal kinetic) and r_t = temporal Wilson in v61's free OS region; O cap S = {c_t = r_t > 0, 0 < M < r_t};")
print("at v61's (r_t, M) = (1, M_EXACT) the pair selects c_t = 1 (v61's declared clock) and a = d = 1/2; the admissible R-even couplings")
print("form the cone K (scale = source scale), so the pair does NOT fix C12.")
