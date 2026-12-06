"""P1.3f certificate (lane s1): C11 (MAP_SPEC reading R1) does not fix C12 for source-function joins on the v61 route.

Exit status is non-zero on any failure.  Exact arithmetic throughout (fractions / sympy / numpy int64), except one float
anchor of the rebuilt pieces against the archived v61 operator (as in P1.3d).  Native objects: the icosahedron faces,
P3, P5, Ph and the A5 rotations from cathedral_engine; M and P8 from cathedral_engine.histories; the archived v61 lattice
(Newton_Cathedral_Full_v61.py, imported, not copied; R_EXACT and M_EXACT unmodified).  No fitted or measured input, no
random matrices.

Parts
  A  native source data: K0 rebuilt from A5 orbitals, K0^T K0 = c P3, K0 K0^T = c P5, K = K0/sqrt(c) a partial isometry,
     X^2 = Ph; U_h = M Ph / sqrt2 is an isometry (Ph M^T M Ph = 2 Ph); H8 has no A5-invariant vector.
  B  dilation and image: s(t y) = |t|^2 s(y) for all four (1,1) forms; the R-even image is the closed quadrant;
     the A5-commutant map A = P3/2 + P5/3 rescales (s3, s5) independently; the Gram cone bound.
  C  the readings of C11 for a source-function join (symbolic / exact).
  D  the C11-normalised source domain (||y|| <= 1): the post-C13 R-even (1,1) admissible set is an open, unbounded
     8-dimensional polyhedron containing the unjoined point; native anchors on the archived operator.
"""
from __future__ import annotations

import importlib.util
import itertools
import sys
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO))
from cathedral_engine.geometry import icosahedron, a5_rotations, ih_symmetries  # noqa: E402
from cathedral_engine.histories import M_matrix, carrier_projectors  # noqa: E402

V61_REL = "research_archive/2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py"
N_OK = 0


def ok(cond, msg):
    global N_OK
    if not cond:
        print("FAIL:", msg)
        raise SystemExit(1)
    N_OK += 1
    print("PASS:", msg)


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, REPO / rel)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


# ============================================================================= Part A
print("== Part A: native source data ==")
ico = icosahedron()
P3 = sp.Matrix(ico["P3"])
P5 = sp.Matrix(ico["P5"])
Ph = sp.Matrix(ico["Ph"])
Z20 = sp.zeros(20, 20)
ok(P3 * P3 == P3 and P5 * P5 == P5 and P3 * P5 == Z20 and P3 + P5 == Ph and P3.trace() == 4 and P5.trace() == 4,
   "P3, P5 are orthogonal rank-4 projectors with P3 + P5 = Ph on the 20 faces (exact, cathedral_engine)")

FACES = [frozenset(f) for f in ico["faces"]]
FIDX = {f: i for i, f in enumerate(FACES)}
ROT = [tuple(FIDX[frozenset(g[v] for v in f)] for f in FACES) for g, _ in a5_rotations()]
ok(len(set(ROT)) == 60, "A5 = the 60 proper rotations act faithfully on the 20 faces")


def commutes(Pm, perm):
    return all(Pm[perm[i], perm[j]] == Pm[i, j] for i in range(20) for j in range(20))


ok(all(commutes(P3, g) and commutes(P5, g) for g in ROT), "P3 and P5 commute with all 60 rotations (exact)")

# A5 orbitals on ordered face pairs -> cross intertwiners P5 A P3 (Q53 Theorem B rule)
seen, orbitals = set(), []
for i, j in itertools.product(range(20), repeat=2):
    if (i, j) in seen:
        continue
    orb = {(g[i], g[j]) for g in ROT}
    seen |= orb
    orbitals.append(orb)
cross = []
for orb in orbitals:
    A = sp.zeros(20, 20)
    for i, j in orb:
        A[i, j] = 1
    cross.append(P5 * A * P3)
nz = [m for m in cross if any(x != 0 for x in m)]
ok(len(orbitals) == 8 and len(nz) > 0 and sp.Matrix([list(m) for m in nz]).rank() == 1,
   f"{len(orbitals)} A5 orbitals on face pairs; their cross parts P5 A P3 span exactly one dimension: Hom_A5(4_3, 4_5) = 1")
K0 = nz[0]
den = sp.ilcm(*[sp.fraction(x)[1] for x in K0])
K0 = K0 * den
g_ = sp.igcd(*[int(x) for x in K0 if x != 0])
K0 = K0 / g_
cK = (K0.T * K0).trace() / 4
ok(all(x.is_integer for x in K0) and K0.T * K0 == cK * P3 and K0 * K0.T == cK * P5 and cK == 60,
   f"primitive integer K0: K0^T K0 = {cK} P3, K0 K0^T = {cK} P5 (exact; Q53 Theorem B's c = 60 re-derived)")
ok(all(commutes(K0, g) for g in ROT), "K0 commutes with all 60 rotations (A5-equivariant 4_3 -> 4_5)")
Xm = K0 + K0.T                     # sqrt(60) X, X = K + K^T with K = K0/sqrt(60)
Ym = K0 - K0.T
ok(Xm * Xm == 60 * Ph and K0 * K0 == Z20,
   "with K = K0/sqrt60: K^T K = P3, K K^T = P5 (partial isometry), K^2 = 0 and X^2 = (K + K^T)^2 = Ph: X has eigenvalues +-1 on H8")
Mm = sp.Matrix(M_matrix())
ok(Ph * Mm.T * Mm * Ph == 2 * Ph,
   "U_h = M Ph / sqrt2 is an isometry on H8: Ph M^T M Ph = 2 Ph (exact), so a normalised history h gives ||U_h^dag h|| = ||P8 h|| <= 1")
P8 = sp.Matrix(carrier_projectors()["P8"])
ok(P8 * P8 == P8 and P8.trace() == 8, "P8 = M Ph M^T / 2 is a rank-8 projector on C^64 (the target of Q60's frame identity)")
inv_count = sum(sum(Ph[g[i], i] for i in range(20)) for g in ROT)
ok(inv_count == 0,
   "sum over A5 of tr(Ph Pi_g) = 0: H8 has no A5-invariant vector, so every A5-equivariant LINEAR source map into A5-trivial matter is 0 (Q53 Thm A)")

# ============================================================================= Part B
print("== Part B: dilation, image and commutant rescaling ==")
I = sp.I


def form(Pm, y):
    return sp.expand((y.H * Pm * y)[0, 0])


def forms(y):
    """(s3, s5, sqrt60 sX, sqrt60 sY): the four A5-invariant (1,1) forms; sY uses the Hermitian i Y."""
    return (form(P3, y), form(P5, y), form(Xm, y), form(I * Ym, y))


E = [sp.Matrix([1 if k == i else 0 for k in range(20)]) for i in range(20)]
Y_TEST = [Ph * E[0], Ph * (E[1] + 2 * I * E[7]), Ph * (3 * E[2] - E[11] + I * E[19]), P3 * E[4] + (1 - I) * P5 * E[9]]
LAMS = [sp.Integer(2), sp.Rational(1, 3), 1 + I, sp.Rational(-2, 5) + 3 * I]
hom_ok = True
for y in Y_TEST:
    f0 = forms(y)
    ok(all(sp.im(v) == 0 for v in f0), f"the four forms are real at a test source (exact): {tuple(str(v) for v in f0)}")
    for lam in LAMS:
        fl = forms(lam * y)
        hom_ok &= all(sp.expand(a - sp.expand(lam * sp.conjugate(lam)) * b) == 0 for a, b in zip(fl, f0))
ok(hom_ok, "s(lambda y) = |lambda|^2 s(y) for all four forms, 4 test sources x 4 complex lambda (exact Gaussian rationals)")
u, v = P3 * E[0], P5 * E[0]
su, sv = form(P3, u), form(P5, v)
img_ok = su > 0 and sv > 0
for al, be in [(0, 0), (1, 0), (0, 1), (sp.Rational(2, 3), 5), (7, sp.Rational(1, 9))]:
    yy = al * u + be * v
    img_ok &= form(P3, yy) == al ** 2 * su and form(P5, yy) == be ** 2 * sv
ok(img_ok, "R-even image: s3(alpha u + beta v) = alpha^2 s3(u), s5 = beta^2 s5(v) with no cross term (u in 4_3, v in 4_5): "
           "(s3, s5) runs over the whole closed quadrant")
A_c = P3 / 2 + P5 / 3
ok(all(commutes(A_c, g) for g in ROT), "A = P3/2 + P5/3 lies in the A5 commutant (exact, all 60 rotations)")
resc_ok = True
for y in Y_TEST:
    s3, s5, sx, sy = forms(y)
    t3, t5, tx, ty = forms(A_c * y)
    resc_ok &= (t3 == s3 / 4 and t5 == s5 / 9 and tx == sx / 6 and ty == sy / 6)
ok(resc_ok, "y -> A y rescales (s3, s5, sX, sY) -> (s3/4, s5/9, sX/6, sY/6) (exact): the quadrant is mapped onto itself, so "
            "an image-set constraint cannot tell d3 from 4 d3 or d5 from 9 d5")
gram_ok = True
for y in Y_TEST + [u + v, u + I * v, 2 * u - 3 * v]:
    s3, s5, sx, sy = forms(y)
    gram_ok &= (sx ** 2 + sy ** 2) / 60 <= 4 * s3 * s5
ok(gram_ok, "Gram cone bound sX^2 + sY^2 <= 4 s3 s5 (normalised K = K0/sqrt60) at 7 sources (exact): the (1,1) image is the "
            "PSD cone of 2x2 Gram matrices, a cone (closed under t > 0)")

# ============================================================================= Part C
print("== Part C: the readings of C11 for a source-function join ==")
eps, tt = sp.symbols("epsilon t", positive=True)
ysym = sp.Matrix(sp.symbols("y0:8"))
Hs = [sp.Matrix(8, 8, lambda i, j, k=k: sp.Symbol(f"h{k}_{min(i, j)}{max(i, j)}")) for k in range(2)]
Dl = sp.symbols("D0:2")
Jsym = lambda yv: sum((yv.T * Hs[k] * yv)[0, 0] * Dl[k] for k in range(2))
lin = sp.diff(Jsym(eps * ysym), eps).subs(eps, 0)
ok(sp.expand(lin) == 0 and sp.expand(Jsym(eps * ysym) - eps ** 2 * Jsym(ysym)) == 0,
   "R1-Q60: J(eps y) = eps^2 J(y), so the linear part of every source-function join is 0 (symbolic, generic quadratic forms)")
ok(P8.rank() == 8,
   "hence Q60's frame identity sum_n M_n^dag M_n = P8 reads 0 = P8 (rank 8): C11-Q60 is UNSATISFIABLE by every source-function join")
n_, r_ = sp.symbols("n r", nonnegative=True)
sol = sp.solve([sp.Eq(n_, r_), sp.Eq(4 * n_, 2 * r_)], [n_, r_], dict=True)
ok(sol == [{n_: 0, r_: 0}],
   "R1 pointwise: N(J(t y)) = t^2 N(J(y)) and ||t y|| = t ||y||; equality at t = 1 and t = 2 forces ||y|| = 0: "
   "a pointwise isometry fails at every y != 0 for every d, including d = 0")
q53_ok = True
for y in Y_TEST + [u + v, u + I * v, 2 * u - 3 * v]:
    s3, s5, sx, sy = forms(y)
    q53_ok &= sx ** 2 <= 60 * (s3 + s5) ** 2 and sy ** 2 <= 60 * (s3 + s5) ** 2 and 0 <= s3 <= s3 + s5 and 0 <= s5 <= s3 + s5
ok(q53_ok, "R1-Q53: with K = K0/sqrt60 every basis form obeys |s_alpha(y)| <= ||Ph y||^2 (exact, 7 sources): the "
           "normalisation fixes the units of the source BASIS")
print("NOTE (text, not a check): R1-Q53 is a statement about the forms s_alpha; it contains no equation on the couplings d.")
s3s, s5s, kap = sp.symbols("s3 s5 kappa", nonnegative=True)
g33, g55, g35 = sp.symbols("g33 g55 g35", real=True)
lhs = g33 * s3s ** 2 + 2 * g35 * s3s * s5s + g55 * s5s ** 2            # ||s3 D3 + s5 D5||^2 in any inner-product norm
graded = sp.Poly(sp.expand(lhs - kap ** 2 * (s3s + s5s) ** 2), s3s, s5s).coeffs()
gsol = sp.solve(graded, [g33, g55, g35], dict=True)
ok(gsol == [{g33: kap ** 2, g55: kap ** 2, g35: kap ** 2}] and sp.expand(g33 + g55 - 2 * g35).subs(gsol[0]) == 0,
   "graded isometry ||J(y)|| = kappa ||y||^2 for all y <=> ||D3||^2 = ||D5||^2 = <D3,D5> = kappa^2 <=> D3 = D5 with "
   "||D3|| = kappa (||D3 - D5||^2 = 0): the scale is the declared kappa in a declared norm")
nu = sp.Symbol("nu", positive=True)
moment = sp.Poly(sp.expand(lhs - nu * (s3s ** 2 + s5s ** 2)), s3s, s5s).coeffs()
msol = sp.solve(moment, [g33, g55, g35], dict=True)
ok(msol == [{g33: nu, g55: nu, g35: 0}],
   "moment-map isometry (s3, s5) -> J is an isometry onto its image <=> ||D3||^2 = ||D5||^2 = nu and <D3, D5> = 0")
nu_f = sp.Symbol("nu_f")
both = sp.solve(graded + moment, [g33, g55, g35, kap], dict=True)
joint = sp.solve(graded + [e.subs(nu, nu_f) for e in moment], [g33, g55, g35, kap, nu_f], dict=True)
ok(both == [] and joint == [{g33: 0, g55: 0, g35: 0, kap: 0, nu_f: 0}],
   "the two isometry readings are incompatible: no joint solution with nu > 0, and with nu free the only one is "
   "kappa = nu = 0, D3 = D5 = 0 (D3 = D5 versus D3 orthogonal to D5)")

# ============================================================================= Part D
print("== Part D: the C11-normalised source domain on the archived v61 operator ==")
v61 = load("v61_s1_p13f", V61_REL)
gam_np, _ = v61.gamma_matrices()


def gint(mat):
    re, im = np.rint(mat.real).astype(np.int64), np.rint(mat.imag).astype(np.int64)
    if np.abs(mat - (re + 1j * im)).max() != 0:
        raise SystemExit("FAIL: gamma matrix entries are not Gaussian integers")
    return re, im


GAM = [gint(g) for g in gam_np]
I4 = (np.eye(4, dtype=np.int64), np.zeros((4, 4), np.int64))
R, Mx = Fr(v61.R_EXACT), Fr(v61.M_EXACT)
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
        rev = tuple(-w for w in disp)
        for x, site in enumerate(SITES):
            y_, z_ = IDX[v61.periodic_shift(site, disp)], IDX[v61.periodic_shift(site, rev)]
            s1, s2 = v61.antiperiodic_sign(site, disp), v61.antiperiodic_sign(site, rev)
            re[4 * x:4 * x + 4, 4 * y_:4 * y_ + 4] += s1 * fr
            im[4 * x:4 * x + 4, 4 * y_:4 * y_ + 4] += s1 * fi
            re[4 * x:4 * x + 4, 4 * z_:4 * z_ + 4] += s2 * br
            im[4 * x:4 * x + 4, 4 * z_:4 * z_ + 4] += s2 * bi
    return re, im


EX = {nm: build_exact(nm) for nm in PIECES}
c0 = (3 * R + 1 - Mx, Fr(1), R, Fr(1), Fr(1))          # archived point (m, ks, rs, kt, rt), P1.3d
Xf = sum(float(cv) * (EX[nm][0] + 1j * EX[nm][1]) for cv, nm in zip(c0, PIECES)) / 16.0
arch = v61.wilson_operator_from_links(np.ones((ns, nd), dtype=complex)) - float(Mx) * np.eye(NN)
ok(np.abs(Xf - arch).max() < 1e-13, "c0 = (3R+1-M, 1, R, 1, 1) reproduces the archived v61 Wilson operator - M at flat links (float anchor)")
ok(not EX["K_s"][0].any() and not EX["K_s"][1].any(),
   "K_s = 0 identically at flat links on the archived N_s = 2 lattice (exact: forward and backward spatial hops reach the same "
   "site with opposite signs): delta kappa_s is not merely spectrally invisible (P1.3a Cor. 3), the operator vanishes")
OPS = {"MASS": EX["MASS"], "W_s": EX["W_s"],
       "K_t+W_t": (EX["K_t"][0] + EX["W_t"][0], EX["K_t"][1] + EX["W_t"][1])}


def hs(A, B):
    ar, ai = A
    br, bi = B
    re = int((ar * br + ai * bi).sum())          # Re Tr(A^dag B) for A = ar + i ai, B = br + i bi
    imv = int((ar * bi - ai * br).sum())
    return Fr(re, 256), Fr(imv, 256)


names = list(OPS)
G = [[hs(OPS[a], OPS[b]) for b in names] for a in names]
Gre = sp.Matrix([[sp.Rational(g[0].numerator, g[0].denominator) for g in row] for row in G])
ok(all(g[1] == 0 for row in G for g in row) and Gre.is_symmetric() and all(m > 0 for m in Gre.eigenvals()),
   f"HS Gram matrix of the post-C13 operator directions (1, W_s, K_t + W_t) at flat links is real, symmetric and positive "
   f"definite (exact): {Gre.tolist()}")
ok(Gre[0, 0] == NN,
   f"||1||_HS^2 = {Gre[0, 0]} = 192: a graded isometry with kappa = 1 gives a pure mass shift delta a = 1/sqrt(192) in the HS "
   f"norm, but delta a = 1 in the operator norm or the normalised trace: the fixed value is the declared norm's, not native")

a0, M0 = 1 - Mx, Mx                     # margins of c0 in the C13 subspace (P1.3d)


def admissible(c):
    """P1.3d: O cap S_finite = {kt = rt > 0, 0 < a < rt}; plus the P1.3a chamber mu_j = a + 2 j rs > 0 (j = 1, 2, 3)."""
    m, ks, rs, kt, rt = c
    a = m - 3 * rs
    return kt == rt and rt > 0 and 0 < a < rt and all(a + 2 * j * rs > 0 for j in (1, 2, 3))


def join(c, d3, d5, s3, s5):
    return tuple(c[i] + s3 * d3[i] + s5 * d5[i] for i in range(5))


VERT = [(Fr(0), Fr(0)), (Fr(1), Fr(0)), (Fr(0), Fr(1))]          # the triangle s3, s5 >= 0, s3 + s5 <= 1 (||y|| <= 1)
ok(admissible(c0) and a0 > 0 and M0 > 0 and R > 0,
   f"c0 is admissible with margins a0 = 1 - M = {float(a0):.6f}, M = {float(M0):.6f}, r_s = R = {float(R):.6f} (exact)")
rho = min(a0 / 4, M0 / 5) / 2


def C13_basis_point(z):
    """z in Q^4 -> d = (dm, dks, drs, dkt, drt) with dkt = drt (the C13 subspace, P1.3a Cor. 1)."""
    dm, dks, drs, drt = z
    return (dm, dks, drs, drt, drt)


box_ok = True
for signs in itertools.product((-1, 1), repeat=8):
    d3 = C13_basis_point([rho * s for s in signs[:4]])
    d5 = C13_basis_point([rho * s for s in signs[4:]])
    box_ok &= all(admissible(join(c0, d3, d5, s3, s5)) for s3, s5 in VERT)
ok(box_ok, f"every corner of the box |z| <= rho = {rho} (rho = min(a0/4, M0/5)/2, exact) in the 8-dim C13 subspace is admissible "
           f"on the whole normalised domain (affine in s: triangle vertices suffice; 256 corners x 3 vertices): an open set around 0")
ray_ok = True
for t_ in [Fr(1, 1000), Fr(1), Fr(37, 3), Fr(10 ** 6), Fr(10 ** 12)]:
    d = (t_, Fr(0), Fr(0), t_, t_)
    ray_ok &= all(admissible(join(c0, d, d, s3, s5)) for s3, s5 in VERT)
ok(ray_ok, "the ray d3 = d5 = t (1, 0, 0, 1, 1) (delta a = delta r_t = delta kappa_t = t) is admissible for t up to 10^12: "
           "the admissible set is unbounded (a = a0 + t s, M = M0 unchanged, mu_j grows)")
mid = (Fr(1, 3), Fr(1, 3))
interior_ok = all(admissible(join(c0, C13_basis_point(z3), C13_basis_point(z5), *mid))
                  for z3 in [(rho, 0, 0, 0), (-rho, 0, 0, 0)] for z5 in [(0, 0, rho, rho), (0, 0, -rho, -rho)])
ok(interior_ok, "and at the interior source point (1/3, 1/3) (exact)")
off = (Fr(0), Fr(0), Fr(0), Fr(1, 10 ** 9), Fr(0))
ok(not admissible(join(c0, off, off, Fr(1), Fr(0))),
   "leaving the C13 subspace (delta kappa_t != delta r_t, even by 10^-9) is not admissible: C13 is the only equation, so the "
   "admissible set is open in an 8-dim subspace and has no isolated point; C12 is NOT fixed on the normalised domain")
T6 = sp.zeros(6, 6)
for t in range(6):
    T6[t, (t + 1) % 6] = -1 if t == 5 else 1
SLICE = [[x for x, s in enumerate(SITES) if s[0] == t] for t in range(6)]


def sector_matrix(c, sigma):
    """exact 6x6 matrix of X(c) on span{U_t (x) v_sigma} (g0 v_sigma = sigma v_sigma), with an exact invariance check (P1.3d)."""
    vv = np.array([1, 0, sigma, 0], dtype=object)
    U = []
    for t in range(6):
        vec = np.zeros(NN, dtype=object)
        for x in SLICE[t]:
            vec[4 * x:4 * x + 4] = vv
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


def single_pole_finite(Ms):
    G_ = Ms.inv()
    g = [G_[t, 0] for t in range(6)]
    return all(g[t] * g[t + 2] - g[t + 1] ** 2 == 0 for t in (1, 2, 3)) and all(gi != 0 for gi in g[1:])


NATIVE = [("box corner", C13_basis_point([rho, -rho, rho, rho]), C13_basis_point([-rho, rho, -rho, -rho]), Fr(1), Fr(0)),
          ("box corner", C13_basis_point([rho, -rho, rho, rho]), C13_basis_point([-rho, rho, -rho, -rho]), Fr(0), Fr(1)),
          ("ray t = 5", (Fr(5), Fr(0), Fr(0), Fr(5), Fr(5)), (Fr(5), Fr(0), Fr(0), Fr(5), Fr(5)), Fr(1, 2), Fr(1, 2))]
for lbl, d3, d5, s3, s5 in NATIVE:
    c = join(c0, d3, d5, s3, s5)
    m, ks, rs, kt, rt = (sp.Rational(w.numerator, w.denominator) for w in c)
    for sigma in (1, -1):
        Ms = sector_matrix(c, sigma)
        al, be = (rt - sigma * kt) / 2, (rt + sigma * kt) / 2
        ok(Ms is not None and Ms == (m - 3 * rs) * sp.eye(6) - al * T6 - be * T6.T and single_pole_finite(Ms),
           f"native p = 0 ring of the joined operator at {lbl}, (s3, s5) = ({s3}, {s5}), g0 = {sigma:+d}: exactly "
           f"a - alpha T6 - beta T6^-1 and a single finite pole (Hankel test, exact)")

print(f"\nP1.3f certificate: {N_OK} checks passed.")
print("Proved (exact, within scope): for source-function joins on the v61 route, C11 in reading R1 does not fix C12.")
print("  Q60 frame reading: unsatisfiable (zero linear part).  Pointwise isometry: fails at every y != 0.")
print("  Q53 normalisation: fixes the source basis only.  With the native normalised source domain ||y|| <= 1 the post-C13")
print("  R-even (1,1) admissible set is open in the 8-dim C13 subspace, contains 0 and is unbounded: no isolated coupling.")
print("  Graded and moment-map isometries set a scale only through a declared norm and constant, and contradict each other.")
