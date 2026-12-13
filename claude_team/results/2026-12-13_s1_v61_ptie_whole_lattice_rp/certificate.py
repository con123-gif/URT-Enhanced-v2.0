#!/usr/bin/env python3
"""W19 static part (lane s1, P1.3): link reflection positivity of the WHOLE 192-state P-tied v61 measure at flat links.

W18 (`s1.v61_ptie_full_link_rp`) proved full link RP on the p = 0 sector only. This certificate works on the whole archived
6 x 2^3 lattice (48 sites x 4 spinor components), with the operator rebuilt from the v61 source, and executes:

  Part A  native anchor: the 20 range-<=1 neutral (1,1) pieces of P1.3c rebuilt exactly (Gaussian integers x16) from
          `Newton_Cathedral_Full_v61.py`; the archived point reproduces v61 D_W - M at flat links.
  Part B  the reflection theta (t -> 1 - t on the antiperiodic ring, gamma_0 twist, antilinear anti-automorphism) on all
          192 generators; for EVERY piece, theta(Q_+) against Q_- on the whole lattice (CLASSIFICATION over the 20 pieces),
          and the real coefficient space on which theta(S_+) = S_- holds.
  Part C  the P-tied operator after C13 at flat links, X = m + r_s W_s + r_t (K_t + W_t) + e_on ON_P + e_si SI_P:
          theta(S_+) = S_- on the whole lattice; the cross-plane part is exactly C = -mu sum_beta beta theta(beta) with
          mu = r_t/16 and 8 boundary generators beta, all spatially uniform (p = 0); the seven p != 0 sectors carry
          X = mu_j + e_j g5 g0 with no temporal hop and no cross-plane term.
  Part D  exact cross-checks at census points (python-flint, 192 x 192 rational): det X factorises over the sectors;
          the whole-lattice one-particle forms <g theta(g')> (96 x 96 each) are Hermitian PSD of rank 4 for r_t > 0,
          the static sectors contribute nothing; and at r_t < 0 the form is computed and its inertia printed.

The step from Parts B-C to RP on the whole 2^192-dim positive-half algebra is W18's written derivation (its step 3), which
uses only the hypotheses executed here; it is re-stated in RESULT.md. Exits non-zero on any failure.
"""
from __future__ import annotations

import importlib.util
import itertools
import sys
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np
import flint

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
SRC = REPO / "research_archive/2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py"
spec = importlib.util.spec_from_file_location("v61_s1_w19", SRC)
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


# ============================================================================= Part A
print("== Part A: the 20 range-<=1 pieces (P1.3c rows), exact Gaussian integers x16, from the v61 source ==")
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
R_ARCH, M_ARCH = Fr(v61.R_EXACT), Fr(v61.M_EXACT)
SITES, DIRS, IDX = v61.SITES, v61.DIRECTIONS, v61.SITE_INDEX
ns, nd = len(SITES), len(DIRS)
NL, NN = ns * nd, 4 * ns
ok((ns, nd, NL, NN, v61.NT, v61.NS) == (48, 11, 528, 192, 6, 2),
   "archived lattice: 48 sites (6 x 2^3), 3 spatial + 8 temporal directions, 528 links, 192 states")
ok(np.array_equal(G0[0], np.kron(np.array([[0, 1], [1, 0]]), np.eye(2, dtype=np.int64))) and not G0[1].any()
   and np.array_equal(G5[0], np.kron(np.diag([1, -1]), np.eye(2, dtype=np.int64))) and not G5[1].any(),
   "v61 basis: g0 = s1 (x) 1_2, g5 = s3 (x) 1_2 (real); so g5 g0 = (s3 s1) (x) 1_2 is real")

TIES = {
    "P": {"Om": G5G0, "SI": G5G0, "SG": lambda k: cmul(G5G0, GAM[k]), "TA": cscale(G5, iI), "TB": G5G0},
    "T": {"Om": cscale(G0, iI), "SI": cscale(G0, iI), "SG": lambda k: cmul(G0, GAM[k]), "TA": cscale(I4, iI), "TB": cscale(G0, iI)},
    "E": {"Om": G5, "SI": G5, "SG": lambda k: cscale(cmul(G5, GAM[k]), iI), "TA": cscale(G5G0, iI), "TB": G5},
}
CHI1 = ("MASS", "K_s", "W_s", "K_t", "W_t")
TPIECES = ("ON", "SI", "SG", "TA", "TB")
PIECES = list(CHI1) + [f"{nm}_{t}" for t in TIES for nm in TPIECES]
ok(len(PIECES) == 20, "20 pieces: the chi = 1 family (5) and the P, T, eps tie rows (5 each), as in P1.3c")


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


EX = {nm: build_exact(nm) for nm in PIECES}
ZERO = (np.zeros((NN, NN), np.int64), np.zeros((NN, NN), np.int64))
c0 = {"MASS": 3 * R_ARCH + 1 - M_ARCH, "K_s": Fr(1), "W_s": R_ARCH, "K_t": Fr(1), "W_t": Fr(1)}
X0 = sum(float(c0[nm]) * (EX[nm][0] + 1j * EX[nm][1]) for nm in c0) / 16.0
arch = v61.wilson_operator_from_links(np.ones((ns, nd), complex)) - float(M_ARCH) * np.eye(NN)
ok(np.abs(X0 - arch).max() < 1e-13, "archived point c0 = (3R + 1 - M, 1, R, 1, 1) reproduces v61 wilson_operator_from_links - M at "
                                    f"flat links (max diff {np.abs(X0 - arch).max():.1e})")
flat_zero = [nm for nm in PIECES if ceq(EX[nm], ZERO)]
ok(flat_zero == ["K_s", "SG_P", "SG_T", "SG_E"],
   f"at flat links exactly 4 pieces vanish identically (N_s = 2): {flat_zero}")

S = []
for k in range(3):
    e = tuple(1 if j == k + 1 else 0 for j in range(4))
    Sk = np.zeros((ns, ns), np.int64)
    for x, site in enumerate(SITES):
        Sk[x, IDX[v61.periodic_shift(site, e)]] = 1
    S.append(Sk)
Tm = np.zeros((ns, ns), np.int64)
for x, site in enumerate(SITES):
    Tm[x, IDX[v61.periodic_shift(site, (1, 0, 0, 0))]] = v61.antiperiodic_sign(site, (1, 0, 0, 0))
E48 = np.eye(ns, dtype=np.int64)
P8 = sum(np.linalg.matrix_power(S[0], a) @ np.linalg.matrix_power(S[1], b) @ np.linalg.matrix_power(S[2], cc)
         for a, b, cc in itertools.product((0, 1), repeat=3))
SUMS = S[0] + S[1] + S[2]


def kron2(A, B):
    return np.kron(A, B[0]), np.kron(A, B[1])


ok(ceq(EX["W_s"], kron2(SUMS, cscale(I4, (-16, 0)))) and ceq(EX["MASS"], kron2(E48, cscale(I4, (16, 0)))),
   "W_s(0) = -sum_k S_k (x) 1 and MASS = 1 (exact, x16)")
ok(ceq(EX["K_t"], kron2(P8 @ (Tm - Tm.T), G0)) and ceq(EX["W_t"], kron2(P8 @ (Tm + Tm.T), cscale(I4, (-1, 0)))),
   "K_t(0) = P0 (T - T^-1)/2 (x) g0 and W_t(0) = -P0 (T + T^-1)/2 (x) 1 with P0 = P8/8 (exact, x16): the temporal hop is "
   "projected onto spatially uniform functions")
ok(ceq(EX["ON_P"], kron2(E48, cscale(G5G0, (16, 0)))) and ceq(EX["SI_P"], kron2(SUMS, cscale(G5G0, (16, 0)))),
   "P-tie: ON_P = 1 (x) g5 g0 and SI_P(0) = sum_k S_k (x) g5 g0 (exact, x16)")

# ============================================================================= Part B
print("== Part B: the reflection theta on all 192 generators; theta-parity of every piece on the whole lattice ==")


def refl_t(t):
    return (1 - t) % 6


def refl_sign(t):
    return 1 if (1 - t) >= 0 else -1          # the antiperiodic cover: 1 - t < 0 wraps once (psi(t - 6) = -psi(t))


POS, NEG = (1, 2, 3), (0, 4, 5)
R48 = np.zeros((ns, ns), np.int64)
for x, site in enumerate(SITES):
    t = site[0]
    R48[IDX[(refl_t(t),) + tuple(site[1:])], x] = refl_sign(t)
ok(np.array_equal(R48, R48.T) and np.array_equal(R48 @ R48, E48),
   "site reflection R (t -> 1 - t, sign -1 on wrapping) is a symmetric signed permutation with R^2 = 1 (theta is an involution)")
ok(sorted(refl_t(t) for t in POS) == sorted(NEG) and all(refl_t(refl_t(t)) == t for t in range(6)),
   "theta swaps the positive half {1,2,3} with {0,5,4}: planes 0|1 and 3|4")
RR = np.kron(R48, np.eye(4, dtype=np.int64))
GG = np.kron(E48, G0[0])
ok(np.array_equal(RR @ GG, GG @ RR) and np.array_equal(GG @ GG, np.eye(NN, dtype=np.int64)),
   "R (x) 1 and 1 (x) g0 commute and are real orthogonal involutions")
ok(round(float(np.linalg.det(G0[0].astype(float)))) == 1,
   "det g0 = 1, so theta maps the positive top form to +-(negative top form) with a sign fixed by the ordering only")
pmask = np.array([1 if SITES[i // 4][0] in POS else 0 for i in range(NN)], np.int64)
nmask = np.array([1 if SITES[i // 4][0] in NEG else 0 for i in range(NN)], np.int64)
PP, PN = np.diag(pmask), np.diag(nmask)


def theta_mat(A):
    """theta(psibar A psi) = psibar A^theta psi with A^theta = G R A^dag R G (theta antilinear, anti-multiplicative)."""
    re, im = A
    return GG @ RR @ re.T @ RR @ GG, -(GG @ RR @ im.T @ RR @ GG)


def parts(A):
    re, im = A
    plus = (PP @ re @ PP, PP @ im @ PP)
    minus = (PN @ re @ PN, PN @ im @ PN)
    cross = (re - plus[0] - minus[0], im - plus[1] - minus[1])
    return plus, minus, cross


CLASS = {}
DEFECT = {}
for nm in PIECES:
    plus, minus, cross = parts(EX[nm])
    th = theta_mat(plus)
    d = (th[0] - minus[0], th[1] - minus[1])
    DEFECT[nm] = d
    if ceq(EX[nm], ZERO):
        cls = "zero"
    elif ceq(d, ZERO):
        cls = "even"
    elif ceq(th, cneg(minus)):
        cls = "odd"
    else:
        cls = "mixed"
    CLASS[nm] = (cls, not ceq(cross, ZERO))
expect = {"MASS": "even", "K_s": "zero", "W_s": "even", "K_t": "even", "W_t": "even",
          "ON_P": "even", "SI_P": "even", "SG_P": "zero", "TA_P": "even", "TB_P": "even",
          "ON_T": "odd", "SI_T": "odd", "SG_T": "zero", "TA_T": "odd", "TB_T": "odd",
          "ON_E": "odd", "SI_E": "odd", "SG_E": "zero", "TA_E": "odd", "TB_E": "odd"}
for nm in PIECES:
    print(f"      {nm:5s}: theta-{CLASS[nm][0]:5s}  cross-plane part: {'yes' if CLASS[nm][1] else 'no'}")
ok({nm: CLASS[nm][0] for nm in PIECES} == expect,
   "theta-parity on the whole lattice (CLASSIFICATION of the 20 pieces): even = the chi = 1 family (MASS, W_s, K_t, W_t) and "
   "EVERY P-row piece (ON_P, SI_P, TA_P, TB_P); odd = EVERY T-row and eps-row piece (ON, SI, TA, TB); zero at flat links = "
   "K_s and the three SG; no piece is mixed")
ok([nm for nm in PIECES if CLASS[nm][1]] == ["K_t", "W_t", "TA_P", "TB_P", "TA_T", "TB_T", "TA_E", "TB_E"],
   "exactly the 8 temporal pieces have a cross-plane part; every on-site and spatial piece lives inside one time slice")
# real coefficient space on which theta(S_+) = S_- : kernel of the real-linear defect map R^20 -> matrices
rows = []
for nm in PIECES:
    d = DEFECT[nm]
    rows.append(np.concatenate([d[0].ravel(), d[1].ravel()]))
Dm = np.array(rows, dtype=np.int64)
nzcols = np.nonzero(np.any(Dm != 0, axis=0))[0]
rank_def = flint.fmpz_mat([[int(v) for v in r] for r in Dm[:, nzcols]]).rank()
n_odd = sum(1 for nm in PIECES if CLASS[nm][0] == "odd")
ok(rank_def == n_odd == 8,
   f"the 8 theta-odd defects are linearly independent over Q (rank {rank_def}): for real coefficients theta(S_+) = S_- holds on "
   "the whole lattice iff every T-row and eps-row coefficient vanishes; the compatible space is 12-dim (8 even + 4 zero at flat links)")

# ============================================================================= Part C
print("== Part C: the P-tied operator after C13 at flat links on the whole lattice ==")
PT = ["MASS", "W_s", "K_t", "W_t", "ON_P", "SI_P"]
ok(all(CLASS[nm][0] == "even" for nm in PT),
   "every piece of X_P = m + r_s W_s + r_t (K_t + W_t) + e_on ON_P + e_si SI_P is theta-even, so theta(S_+) = S_- on the whole "
   "192-state lattice identically in the real parameters (m, r_s, r_t, e_on, e_si); the tied temporal hops TA_P, TB_P are "
   "excluded by C13 (P1.3c), and K_s, SG_P vanish at flat links")
ok(all(not CLASS[nm][1] for nm in ("MASS", "W_s", "ON_P", "SI_P")),
   "the cross-plane part of X_P is r_t (K_t + W_t)_cross / 16 only")
HOP = (EX["K_t"][0] + EX["W_t"][0], EX["K_t"][1] + EX["W_t"][1])
ok(not HOP[1].any(), "K_t + W_t is real (x16)")
hop_cross = parts(HOP)[2][0]

# boundary generators, as coefficient vectors on the 192 psi (or psibar) indices
Pm = (np.eye(4, dtype=np.int64) - G0[0])        # 2 P_-
Pp = (np.eye(4, dtype=np.int64) + G0[0])        # 2 P_+
wm = [Pm[:, 0], Pm[:, 1]]                       # basis of im P_- : (1,0,-1,0), (0,1,0,-1)
wp = [Pp[:, 0], Pp[:, 1]]                       # basis of im P_+ : (1,0,1,0), (0,1,0,1)
ok(all(np.array_equal(G0[0] @ w, -w) for w in wm) and all(np.array_equal(G0[0] @ w, w) for w in wp),
   "w in im P_- (g0 w = -w), v in im P_+ (g0 v = +v), integer bases")


def slice_vec(t, spin):
    v = np.zeros(NN, np.int64)
    for x, site in enumerate(SITES):
        if site[0] == t:
            v[4 * x:4 * x + 4] = spin
    return v


# (kind, t, spin): kind 'psi' = sum_x spin^T psi(t,x); kind 'bar' = sum_x psibar(t,x) spin
BND = [("psi", 1, w) for w in wm] + [("bar", 1, v) for v in wp] + [("bar", 3, w) for w in wm] + [("psi", 3, v) for v in wp]
ThetaLin = GG @ RR                               # theta on coefficient vectors (real, so conj is trivial here)


def quad_of_beta_theta_beta(kind, t, spin):
    """matrix M with beta theta(beta) = psibar M psi (Grassmann), for beta of the stated kind."""
    b = slice_vec(t, spin)
    c = ThetaLin @ b                              # theta(beta) coefficients on the other field type
    if kind == "psi":                             # beta = sum b_i psi_i, theta(beta) = sum c_j psibar_j: beta theta = -psibar_j c_j b_i psi_i
        return -np.outer(c, b)
    return np.outer(b, c)                         # beta = sum b_j psibar_j, theta(beta) = sum c_i psi_i


QB = sum(quad_of_beta_theta_beta(*bt) for bt in BND)
# find mu0 with hop_cross = -mu0 * QB  (then C = r_t hop_cross / 16 = -(r_t mu0 / 16) sum beta theta(beta))
nz = np.nonzero(QB)
ratio = {Fr(int(hop_cross[i, j]), int(-QB[i, j])) for i, j in zip(*nz)}
ok(len(ratio) == 1, f"the cross-plane part is proportional to sum_beta beta theta(beta): single ratio {sorted(ratio)}")
mu0 = ratio.pop()
ok(mu0 == Fr(1) and np.array_equal(hop_cross, -QB),
   "C = -(r_t/16) sum_beta beta theta(beta) EXACTLY (all 192 x 192 entries), mu = r_t/16, over the 8 boundary generators "
   "d_c(1) = sum_x w_c.psi(1,x), u-bar_c(1), d-bar_c(3), u_c(3) (c = 0,1)")
Bmat = np.array([slice_vec(t, s) for (_, t, s) in BND])
psi_rows = [slice_vec(t, s_) for (k_, t, s_) in BND if k_ == "psi"]
bar_rows = [slice_vec(t, s_) for (k_, t, s_) in BND if k_ == "bar"]
ok(len(psi_rows) == len(bar_rows) == 4
   and flint.fmpz_mat([[int(v) for v in r] for r in psi_rows]).rank() == 4
   and flint.fmpz_mat([[int(v) for v in r] for r in bar_rows]).rank() == 4,
   "the boundary generators are 4 independent psi-forms and 4 independent psibar-forms in the positive half: 8 independent "
   "odd generators of A_+ (so they extend to a basis of the 192 positive generators)")
def static_vectors():
    for p in itertools.product((0, 1), repeat=3):
        if sum(p) == 0:
            continue
        chi = np.array([(-1) ** (p[0] * s_[1] + p[1] * s_[2] + p[2] * s_[3]) for s_ in SITES], np.int64)
        for t in range(6):
            for a_ in range(4):
                vec = np.zeros(NN, np.int64)
                for x, s_ in enumerate(SITES):
                    if s_[0] == t:
                        vec[4 * x + a_] = chi[x]
                yield vec


SV = list(static_vectors())
ok(len(SV) == 168 and all(not (hop_cross @ v).any() and not (v @ hop_cross).any() for v in SV),
   "the cross-plane part annihilates all 168 static-sector vectors from both sides: every boundary generator is p = 0, "
   "so the seven static sectors contribute no boundary generator (C = 0 there)")
ok(all(not (b @ v).any() for b in Bmat for v in SV), "each boundary generator is orthogonal to all 7 static sectors (it is p = 0)")

# sector decomposition: momentum basis chi_p(x) = prod (-1)^{p.x}, p in {0,1}^3
print("   sector decomposition of X_P on all 8 spatial momenta (exact, x16, symbolic by linearity in the 5 coefficients)")
for p in itertools.product((0, 1), repeat=3):
    j = sum(p)
    chi = np.array([(-1) ** (p[0] * s[1] + p[1] * s[2] + p[2] * s[3]) for s in SITES], np.int64)
    for t in range(6):
        for a in range(4):
            vec = np.zeros(NN, np.int64)
            for x, s in enumerate(SITES):
                if s[0] == t:
                    vec[4 * x + a] = chi[x]
            for nm, scal in (("MASS", None), ("W_s", None), ("ON_P", None), ("SI_P", None)):
                out = EX[nm][0] @ vec
                lam_s = 3 - 2 * j
                spinmat = {"MASS": 16 * np.eye(4, dtype=np.int64), "W_s": -16 * lam_s * np.eye(4, dtype=np.int64),
                           "ON_P": 16 * G5G0[0], "SI_P": 16 * lam_s * G5G0[0]}[nm]
                exp_vec = np.zeros(NN, np.int64)
                for x, s in enumerate(SITES):
                    if s[0] == t:
                        exp_vec[4 * x:4 * x + 4] = chi[x] * spinmat[:, a]
                if not np.array_equal(out, exp_vec):
                    ok(False, f"sector p = {p}: {nm} acts as its static closed form")
            hop_out = HOP[0] @ vec
            if j > 0 and hop_out.any():
                ok(False, f"sector p = {p}: K_t + W_t annihilates the static sector")
ok(True, "on the sector with j = |p| pi-components, MASS, W_s, ON_P, SI_P act as 1, -(3 - 2j), g5 g0, (3 - 2j) g5 g0 (x16); "
         "K_t + W_t annihilates all 7 sectors p != 0: there X_P = mu_j + e_j g5 g0 (mu_j = a + 2 j r_s, e_j = e_on + (3 - 2j) e_si), "
         "time-local, with no cross-plane term")

# ============================================================================= Part D
print("== Part D: exact cross-checks on the whole lattice at census points (python-flint, 192 x 192 rational) ==")


def X_P(m, r_s, r_t, e_on, e_si):
    coeff = {"MASS": m, "W_s": r_s, "K_t": r_t, "W_t": r_t, "ON_P": e_on, "SI_P": e_si}
    return [[sum(coeff[nm] * int(EX[nm][0][i, j]) for nm in coeff) / 16 for j in range(NN)] for i in range(NN)]


def fq(M):
    return flint.fmpq_mat([[flint.fmpq(v.numerator, v.denominator) for v in row] for row in M])


def sector_det(a, r_s, r_t, e_on, e_si):
    """det X_P predicted by the sector decomposition: static (mu_j^2 + e_j^2)^(12 C(3,j)) times the p = 0 ring (24 x 24)."""
    stat = Fr(1)
    for j in (1, 2, 3):
        mu, e = a + 2 * j * r_s, e_on + (3 - 2 * j) * e_si
        stat *= (mu * mu + e * e) ** (12 * [0, 3, 3, 1][j])
    e0 = e_on + 3 * e_si
    A = [[a * (1 if i == k else 0) + e0 * int(G5G0[0][i, k]) for k in range(4)] for i in range(4)]
    Pm_ = [[Fr(int(Pm[i, k]), 2) for k in range(4)] for i in range(4)]
    Pp_ = [[Fr(int(Pp[i, k]), 2) for k in range(4)] for i in range(4)]
    ring = [[Fr(0)] * 24 for _ in range(24)]
    for t in range(6):
        for i in range(4):
            for k in range(4):
                ring[4 * t + i][4 * t + k] += A[i][k]
                tn, sgn = (t + 1) % 6, (-1 if t == 5 else 1)
                ring[4 * t + i][4 * tn + k] -= r_t * sgn * Pm_[i][k]
                ring[4 * tn + i][4 * t + k] -= r_t * sgn * Pp_[i][k]
    dr = fq(ring).det()
    return stat * Fr(int(dr.p), int(dr.q))


def psd_rank_exact(F, n):
    """F an n x n rational Hermitian (here real symmetric) matrix as fmpq_mat. Returns (rank, verdict) where verdict is
    'psd', 'nsd' or 'indefinite', decided exactly through a nonsingular principal minor and the factorisation
    F = F[:,J] F[J,J]^-1 F[J,:] (exact), plus Sylvester on F[J,J]."""
    rk = F.rank()
    J = []
    for i in range(n):
        if F[i, i] != 0:
            trial = J + [i]
            sub = flint.fmpq_mat([[F[r, c] for c in trial] for r in trial])
            if sub.rank() == len(trial):
                J = trial
        if len(J) == rk:
            break
    if len(J) < rk:
        return rk, "no-principal-pivot"
    FJ = flint.fmpq_mat([[F[r, c] for c in J] for r in J])
    FcJ = flint.fmpq_mat([[F[r, c] for c in J] for r in range(n)])
    FJc = flint.fmpq_mat([[F[r, c] for c in range(n)] for r in J])
    if FcJ * FJ.inv() * FJc != F:
        return rk, "no-factorisation"
    minors = [flint.fmpq_mat([[FJ[r, c] for c in range(k)] for r in range(k)]).det() for k in range(1, rk + 1)]
    if all(mm > 0 for mm in minors):
        return rk, "psd"
    if all((mm > 0 if k % 2 == 0 else mm < 0) for k, mm in enumerate(minors, start=1)):
        return rk, "nsd"
    return rk, "indefinite?"


posidx = [i for i in range(NN) if pmask[i]]
CENSUS = [  # (m-free a, r_s, r_t, e_on, e_si); m = a + 3 r_s
    (1 - M_ARCH, R_ARCH, Fr(1), Fr(1, 3), Fr(-1, 7)),
    (Fr(2), Fr(1, 2), Fr(3, 2), Fr(-1, 7), Fr(1, 2)),
    (Fr(-1, 2), Fr(1), Fr(1), Fr(3), Fr(1, 5)),
    (1 - M_ARCH, R_ARCH, Fr(1), Fr(0), Fr(0)),
]
for (a, r_s, r_t, e_on, e_si) in CENSUS:
    X = fq(X_P(a + 3 * r_s, r_s, r_t, e_on, e_si))
    dX = X.det()
    pred = sector_det(a, r_s, r_t, e_on, e_si)
    ok(Fr(int(dX.p), int(dX.q)) == pred and pred != 0,
       f"census (a, r_s, r_t, e_on, e_si) = ({float(a):.4g}, {float(r_s):.4g}, {r_t}, {e_on}, {e_si}): det X (192 x 192, exact) = "
       f"det(p = 0 ring) x prod_j (mu_j^2 + e_j^2)^(12 C(3,j)) != 0")
    Xi = X.inv()
    # one-particle forms on the whole positive half: F_psi[i,j] = <psi_i theta(psi_j)>, F_bar[i,j] = <psibar_i theta(psibar_j)>
    # <psi_u psibar_v> = (X^-1)_{uv}; theta(psi_j) = sum_k (RG)_{kj} psibar_k; theta(psibar_j) = sum_k (RG)_{kj} psi_k
    RGq = fq([[Fr(int(v)) for v in row] for row in (RR @ GG)])
    G1 = Xi * RGq                                   # (X^-1 R G)_{i j} = <psi_i theta(psi_j)>
    G2 = RGq.transpose() * Xi                       # <psibar_i theta(psibar_j)> = -<psi_k psibar_i>(RG)_{kj} -> sign below
    Fpsi = flint.fmpq_mat([[G1[i, j] for j in posidx] for i in posidx])
    Fbar = flint.fmpq_mat([[-G2[j, i] for j in posidx] for i in posidx])
    ok(Fpsi == Fpsi.transpose() and Fbar == Fbar.transpose(),
       "   whole-lattice one-particle forms <psi theta(psi')> and <psibar theta(psibar')> (96 x 96 each) are real symmetric")
    rp, vp = psd_rank_exact(Fpsi, 96)
    rb, vb = psd_rank_exact(Fbar, 96)
    ok((rp, vp, rb, vb) == (4, "psd", 4, "psd"),
       f"   both are PSD of rank exactly 4 (psi: {rp}, {vp}; psibar: {rb}, {vb}) = 2 copies x rank 2 of the p = 0 sector (P1.3e); "
       "the 7 static sectors (168 of the 192 states) add nothing")
    # the static part of the propagator is time-local: no entry of X^-1 joins a static state at t in POS to t' in NEG
    stat_blocks = 0
    for p in itertools.product((0, 1), repeat=3):
        if sum(p) == 0:
            continue
        chi = [(-1) ** (p[0] * s[1] + p[1] * s[2] + p[2] * s[3]) for s in SITES]
        for t in POS:
            for a_ in range(4):
                vec = flint.fmpq_mat(NN, 1, [chi[i // 4] if (SITES[i // 4][0] == t and i % 4 == a_) else 0 for i in range(NN)])
                col = Xi * vec
                if any(col[i, 0] != 0 for i in range(NN) if SITES[i // 4][0] != t):
                    stat_blocks += 1
    ok(stat_blocks == 0, "   X^-1 maps every static-sector vector at t in {1,2,3} into the same time slice (time-local, no pole)")



def inertia(F):
    """exact inertia (n+, n-, n0) of a real symmetric rational matrix by Descartes' rule on its real-rooted charpoly."""
    cf = [c for c in F.charpoly().coeffs()]            # low -> high
    n0 = next(i for i, c in enumerate(cf) if c != 0)

    def changes(seq):
        sg = [1 if c > 0 else -1 for c in seq if c != 0]
        return sum(1 for u, v in zip(sg, sg[1:]) if u != v)
    npos = changes(cf[::-1])
    nneg = changes([c * (-1) ** i for i, c in enumerate(cf)][::-1])
    return npos, nneg, n0


# r_t < 0 (W18 (iv) gives the full-algebra failure on p = 0; here the whole-lattice one-particle form is computed exactly)
for (a, r_s, r_t, e_on, e_si) in ((Fr(1, 2), Fr(1, 2), Fr(-1), Fr(1, 3), Fr(-1, 7)), (Fr(1, 2), Fr(1, 2), Fr(1), Fr(1, 3), Fr(-1, 7))):
    X = fq(X_P(a + 3 * r_s, r_s, r_t, e_on, e_si))
    dX = X.det()
    ok(Fr(int(dX.p), int(dX.q)) == sector_det(a, r_s, r_t, e_on, e_si) != 0,
       f"r_t = {r_t} census (a, r_s, e_on, e_si) = (1/2, 1/2, 1/3, -1/7): det X factorises over the sectors, != 0")
    Xi = X.inv()
    RGq = fq([[Fr(int(v)) for v in row] for row in (RR @ GG)])
    G1 = Xi * RGq
    Fpsi = flint.fmpq_mat([[G1[i, j] for j in posidx] for i in posidx])
    inr = inertia(Fpsi)
    print(f"      r_t = {r_t}: whole-lattice <psi theta(psi')> inertia (n+, n-, n0) = {inr}; det X {'> 0' if dX > 0 else '< 0'}")
    if r_t > 0:
        ok(inr == (4, 0, 92), "   exact inertia (Descartes on the charpoly) confirms PSD of rank 4 at r_t = 1")
    else:
        ok(inr[0] == 0 and inr[1] == 4 and inr[2] == 92,
           "   at r_t = -1 the whole-lattice one-particle form is negative semidefinite of rank 4 while det X > 0: RP fails "
           "already at one particle (consistent with W18 (iv) on p = 0)")
        ok(dX > 0, "   det X > 0 at this r_t < 0 point, so the failure is not a sign of Z")

print(f"\nALL {N_OK} CHECKS PASSED (sandbox). Theorem W19-static: on the whole archived 6 x 2^3 lattice at flat links, the P-tied "
      "action after C13 satisfies S = S_+ + theta(S_+) + C with C = -(r_t/16) sum of 8 p = 0 boundary terms; by W18's derivation "
      "the whole 192-state measure is link-RP iff r_t >= 0, and its OS form has rank 2^8 = 256: the static sectors carry no "
      "OS states.")
