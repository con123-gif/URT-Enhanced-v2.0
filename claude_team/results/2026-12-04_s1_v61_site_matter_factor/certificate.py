#!/usr/bin/env python3
"""P1.2 (lane s1): the lattice-symmetric site-diagonal matter factor of the neutral (1,1) class on the archived v61 family.

Part A  exact Gaussian-rational term model of h(theta) = (1 x g5)(D_W(e^{i theta}) - M), built from the archived
        Newton_Cathedral_Full_v61.py (imported, not copied; R_EXACT, M_EXACT unmodified), cross-checked in floating
        point against v61.wilson_operator_from_links at flat and at one deterministic non-flat link configuration.
Part B  eight explicit local covariant (anti)symmetries rho h(theta) rho^-1 = eps h(theta'), verified EXACTLY on every
        one of the 1824 link terms and on the on-site term, plus a floating-point check of the full 192x192 identity.
        Group generated on the gamma indices (order 96 = B3 x Z2), site transitivity, stabiliser of the origin.
Part C  twisted invariants: Hermitian 4x4 insertions Gamma with U Gamma U^-1 = eps * chi * Gamma for every generator,
        for each of the four parity ties chi; exact rational nullspaces on the 16-dim Hermitian Clifford basis.
Part D  the airtight lower bound for the full symmetry group (on-site block m g5 with m != 0, exact).

Exits non-zero on any failure. Standard library + numpy. No fitted or measured inputs; no random matrices.
"""
from __future__ import annotations

import importlib.util
import itertools
import sys
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
SRC = REPO / "research_archive/2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py"
spec = importlib.util.spec_from_file_location("v61_s1_p12", SRC)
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


# ----------------------------------------------------------------------------- exact Q(i) and 4x4 matrices
class C:
    __slots__ = ("re", "im")

    def __init__(s, re=0, im=0):
        s.re = Fr(re)
        s.im = Fr(im)

    def __add__(s, o):
        return C(s.re + o.re, s.im + o.im)

    def __sub__(s, o):
        return C(s.re - o.re, s.im - o.im)

    def __mul__(s, o):
        return C(s.re * o.re - s.im * o.im, s.re * o.im + s.im * o.re)

    def __neg__(s):
        return C(-s.re, -s.im)

    def conj(s):
        return C(s.re, -s.im)

    def __eq__(s, o):
        return s.re == o.re and s.im == o.im

    def __hash__(s):
        return hash((s.re, s.im))

    def c(s):
        return complex(float(s.re), float(s.im))


ZERO, ONE, I_ = C(0), C(1), C(0, 1)
UNITS = [C(1), C(0, 1), C(-1), C(0, -1)]          # quarter turns 0,1,2,3


def M4(rows):
    return tuple(tuple(r) for r in rows)


def exact(np_m):
    out = []
    for i in range(4):
        row = []
        for j in range(4):
            z = complex(np_m[i, j])
            a, b = round(z.real), round(z.imag)
            assert abs(z - complex(a, b)) < 1e-15
            row.append(C(a, b))
        out.append(row)
    return M4(out)


def mm(A, B):
    return M4([[sum((A[i][k] * B[k][j] for k in range(4)), ZERO) for j in range(4)] for i in range(4)])


def madd(A, B):
    return M4([[A[i][j] + B[i][j] for j in range(4)] for i in range(4)])


def msc(A, s):
    return M4([[A[i][j] * s for j in range(4)] for i in range(4)])


def dag(A):
    return M4([[A[j][i].conj() for j in range(4)] for i in range(4)])


def tr(A):
    return sum((A[i][i] for i in range(4)), ZERO)


def tonp(A):
    return np.array([[A[i][j].c() for j in range(4)] for i in range(4)])


EYE = M4([[ONE if i == j else ZERO for j in range(4)] for i in range(4)])
NEG = C(-1)

# ----------------------------------------------------------------------------- Part A: exact term model
print("== Part A: exact term model of the archived v61 Hermitian kernel h(theta) ==")
gam_np, g5_np = v61.gamma_matrices()
gam = [exact(g) for g in gam_np]
g5 = exact(g5_np)
r, Mw = Fr(v61.R_EXACT), Fr(v61.M_EXACT)
SITES, DIRS, IDX = v61.SITES, v61.DIRECTIONS, v61.SITE_INDEX
ns, nd = len(SITES), len(DIRS)
ok((ns, nd, ns * nd, v61.NT, v61.NS) == (48, 11, 528, 6, 2), "48 sites = 6 time slices x 2^3, 11 directions (3 spatial + 8 temporal), 528 links")
ok(all(madd(mm(gam[mu], gam[nu]), mm(gam[nu], gam[mu])) == msc(EYE, C(2 if mu == nu else 0)) for mu in range(4) for nu in range(4)),
   "Clifford relations {g_mu, g_nu} = 2 delta_mu,nu for the archived gamma matrices (all 16 pairs)")
ok(all(dag(g) == g for g in gam) and dag(g5) == g5, "gamma_0..3 and gamma_5 are Hermitian")
ok(g5 == msc(mm(mm(gam[0], gam[1]), mm(gam[2], gam[3])), NEG), "gamma_5 = -g0 g1 g2 g3 in the archived convention")
m_on = 3 * r + 1 - Mw
ok(m_on != 0, f"on-site coefficient m = 3R + 1 - M = {m_on} (exact rational) is non-zero")
ok(r != 0, f"Wilson parameter R = {r} is non-zero")
half, sixteenth = C(Fr(1, 2)), C(Fr(1, 16))
rI = msc(EYE, C(r))


def fwd(d):
    return msc(madd(gam[d + 1], msc(rI, NEG)), half) if d < 3 else msc(madd(gam[0], msc(EYE, NEG)), sixteenth)


def bwd(d):
    return msc(madd(msc(gam[d + 1], NEG), msc(rI, NEG)), half) if d < 3 else msc(madd(msc(gam[0], NEG), msc(EYE, NEG)), sixteenth)


terms = {}          # (x, y) -> list of (link, cj, T): block_xy(h) = sum T e^{+i theta_link} (cj=0) or e^{-i theta_link} (cj=1)
for d, disp in enumerate(DIRS):
    rev = tuple(-v for v in disp)
    for x, site in enumerate(SITES):
        y = IDX[v61.periodic_shift(site, disp)]
        z = IDX[v61.periodic_shift(site, rev)]
        terms.setdefault((x, y), []).append((x * nd + d, 0, mm(g5, msc(fwd(d), C(v61.antiperiodic_sign(site, disp))))))
        terms.setdefault((x, z), []).append((z * nd + d, 1, mm(g5, msc(bwd(d), C(v61.antiperiodic_sign(site, rev))))))
ONSITE = mm(g5, msc(EYE, C(m_on)))
ok(all(x != y for x, y in terms), "no link term is site-diagonal: the on-site block of h(theta) is m*g5 for every theta")
ok(sum(len(v) for v in terms.values()) == 2 * ns * nd, "1056 = 2 x 528 link terms (each link: one e^{+i theta}, one e^{-i theta})")


def h_model(theta):
    h = np.zeros((4 * ns, 4 * ns), complex)
    on = tonp(ONSITE)
    for x in range(ns):
        h[4 * x:4 * x + 4, 4 * x:4 * x + 4] = on
    for (x, y), lst in terms.items():
        for l, cj, T in lst:
            h[4 * x:4 * x + 4, 4 * y:4 * y + 4] += (np.exp(-1j * theta[l]) if cj else np.exp(1j * theta[l])) * tonp(T)
    return h


G5 = np.kron(np.eye(ns), g5_np)


def h_v61(theta):
    return G5 @ (v61.wilson_operator_from_links(np.exp(1j * theta.reshape(ns, nd))) - float(Mw) * np.eye(4 * ns))


theta_flat = np.zeros(ns * nd)
theta_det = np.array([((l + 1) * 3) % 17 / 7.0 for l in range(ns * nd)])      # deterministic, non-flat (as in Q53)
for nm, th in (("flat", theta_flat), ("deterministic non-flat", theta_det)):
    err = np.abs(h_model(th) - h_v61(th)).max()
    ok(err < 1e-13, f"exact term model == archived v61 kernel (1 x g5)(D_W - M) at {nm} links (max diff {err:.1e})")

# ----------------------------------------------------------------------------- Part B: explicit (anti)symmetries
print("== Part B: explicit local covariant (anti)symmetries rho h(theta) rho^-1 = eps h(theta') ==")


def inverse_if_scaled_unitary(U):
    P = mm(U, dag(U))
    c = P[0][0]
    ok(P == msc(EYE, c) and c.im == 0 and c.re > 0, f"U U^dagger = {c.re} * 1 (U is a scaled unitary)")
    return msc(dag(U), C(1 / c.re))


def signed_perm(U, Uinv):
    """U g_mu U^-1 = s_mu g_{pi(mu)}; returns (pi, s)."""
    pi, s = [], []
    for mu in range(4):
        W = mm(mm(U, gam[mu]), Uinv)
        hit = [(nu, sg) for nu in range(4) for sg in (1, -1) if W == msc(gam[nu], C(sg))]
        ok(len(hit) == 1, f"  U g{mu} U^-1 = {'+' if hit and hit[0][1] > 0 else '-'}g{hit[0][0] if hit else '?'}")
        pi.append(hit[0][0])
        s.append(hit[0][1])
    return pi, s


def point_site_map(pi, s):
    """site map of a point symmetry with gamma signed permutation (pi, s): x'_{pi(k)} = x_k mod 2, t' = s_0 t mod 6."""
    ok(pi[0] == 0, "  time axis is preserved (pi(0) = 0)")
    sig = []
    for (t, *x) in SITES:
        new = [0, 0, 0, 0]
        new[0] = (s[0] * t) % v61.NT
        for k in (1, 2, 3):
            new[pi[k]] = x[k - 1] % v61.NS
        sig.append(IDX[tuple(new)])
    ok(sorted(sig) == list(range(ns)), "  site map is a bijection of the 48 sites")
    return sig


def translation_map(shift):
    return [IDX[v61.periodic_shift(site, shift)] for site in SITES]


def verify(name, sig, U, Uinv):
    conj = lambda A: mm(mm(U, A), Uinv)
    img = conj(ONSITE)
    eps = 1 if img == ONSITE else (-1 if img == msc(ONSITE, NEG) else 0)
    ok(eps != 0, f"  on-site: U (m g5) U^-1 = {eps:+d} m g5, so eps = {eps:+d}")
    cache, mapping = {}, {}
    for (x, y), lst in terms.items():
        tgt = terms.get((sig[x], sig[y]))
        if tgt is None or len(tgt) != len(lst):
            ok(False, f"  block ({x},{y}) has no matching image block")
        for l, cj, T in lst:
            key = (T, cj)
            if key not in cache:
                cache[key] = conj(T)
            W = cache[key]
            hit = [(l2, cj2, q) for (l2, cj2, T2) in tgt for q, u in enumerate(UNITS) if W == msc(T2, u * C(eps))]
            if len(hit) != 1:
                ok(False, f"  term of link {l} in block ({x},{y}) maps to eps*unit*term in {len(hit)} ways")
            mapping[(l, cj)] = hit[0]
    ok(len(mapping) == 1056 and len({(a, b) for a, b, _ in mapping.values()}) == 1056,
       "  every one of the 1056 link terms maps EXACTLY to eps * (unit phase) * a link term of the image block, bijectively")
    aff = {}
    for (l, cj), (l2, cj2, q) in mapping.items():
        s_in, s_out = (1 if cj == 0 else -1), (1 if cj2 == 0 else -1)
        entry = (l, s_in * s_out, (s_out * q) % 4)          # theta'_{l2} = sign*theta_l + quarter*pi/2
        if aff.setdefault(l2, entry) != entry:
            ok(False, f"  inconsistent affine image for link {l2}")
    ok(len(aff) == 528, "  the induced link map theta -> theta' is a consistent affine bijection (signed permutation + quarter-turn shifts)")
    thp = np.zeros(ns * nd)
    for l2, (l, sg, q) in aff.items():
        thp[l2] = sg * theta_det[l] + q * np.pi / 2
    rho = np.zeros((4 * ns, 4 * ns), complex)
    rinv = np.zeros((4 * ns, 4 * ns), complex)
    Un, Uin = tonp(U), tonp(Uinv)
    for x in range(ns):
        rho[4 * sig[x]:4 * sig[x] + 4, 4 * x:4 * x + 4] = Un
        rinv[4 * x:4 * x + 4, 4 * sig[x]:4 * sig[x] + 4] = Uin
    err = np.abs(rho @ h_v61(theta_det) @ rinv - eps * h_v61(thp)).max()
    ok(err < 1e-12, f"  float check on the archived operator at non-flat links: |rho h(theta) rho^-1 - ({eps:+d}) h(theta')| = {err:.1e}")
    return eps


GENS = {}
for k in (1, 2, 3):
    sh = tuple(1 if i == k else 0 for i in range(4))
    print(f"-- spatial translation e{k}")
    GENS[f"T_e{k}"] = (translation_map(sh), EYE, EYE, ([0, 1, 2, 3], [1, 1, 1, 1]))
print("-- time translation t -> t+1")
GENS["T_t"] = (translation_map((1, 0, 0, 0)), EYE, EYE, ([0, 1, 2, 3], [1, 1, 1, 1]))
POINT = {
    "Rot12": madd(EYE, mm(gam[1], gam[2])),        # quarter turn in the (x1, x2) plane
    "Rot23": madd(EYE, mm(gam[2], gam[3])),        # quarter turn in the (x2, x3) plane
    "Par": gam[0],                                 # spatial inversion
    "TRev": mm(mm(gam[1], gam[2]), gam[3]),        # time reversal t -> -t
}
for nm, U in POINT.items():
    print(f"-- point generator {nm}")
    Uinv = inverse_if_scaled_unitary(U)
    pi, s = signed_perm(U, Uinv)
    GENS[nm] = (point_site_map(pi, s), U, Uinv, (pi, s))
EPS = {}
for nm, (sig, U, Uinv, ps) in GENS.items():
    print(f"-- verify {nm}")
    EPS[nm] = verify(nm, sig, U, Uinv)

# eps = s_0 * det(R) on every generator
def det_R(pi, s):
    perm = [pi[k] - 1 for k in (1, 2, 3)]
    inv = sum(1 for a in range(3) for b in range(a + 1, 3) if perm[a] > perm[b])
    return (-1) ** inv * s[1] * s[2] * s[3]


for nm, (sig, U, Uinv, (pi, s)) in GENS.items():
    ok(EPS[nm] == s[0] * det_R(pi, s), f"{nm}: eps = s_0 det R = {EPS[nm]:+d} (s_0 = {s[0]:+d}, det R = {det_R(pi, s):+d})")

# group generated on the gamma indices
def sp_matrix(pi, s):
    return tuple(tuple(s[mu] if pi[mu] == nu else 0 for mu in range(4)) for nu in range(4))


def spmul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)) for i in range(4))


gens_sp = [sp_matrix(*ps) for (_, _, _, ps) in GENS.values()]
grp = {tuple(tuple(int(i == j) for j in range(4)) for i in range(4))}
frontier = list(grp)
while frontier:
    new = []
    for a in frontier:
        for g in gens_sp:
            b = spmul(g, a)
            if b not in grp:
                grp.add(b)
                new.append(b)
    frontier = new
allB3Z2 = set()
for perm in itertools.permutations((1, 2, 3)):
    for signs in itertools.product((1, -1), repeat=4):
        allB3Z2.add(sp_matrix([0, *perm], list(signs)))
ok(len(grp) == 96 and grp == allB3Z2,
   "the spinor factors of the 8 generators induce ALL 96 signed permutations of (g0 | g1, g2, g3) that keep time and space apart (B3 x Z2)")

# site transitivity and the stabiliser of the origin
def site_orbit(names):
    orbit, frontier = {0}, [0]
    while frontier:
        new = []
        for x in frontier:
            for nm in names:
                y = GENS[nm][0][x]
                if y not in orbit:
                    orbit.add(y)
                    new.append(y)
        frontier = new
    return orbit


TRANS = ["T_e1", "T_e2", "T_e3", "T_t"]
ok(len(site_orbit(TRANS)) == 48, "the four translations alone are transitive on the 48 sites (spinor factor 1, eps = +1)")
ok(len(site_orbit(list(GENS))) == 48, "hence the exhibited group G0 is site-transitive")
ok(all(GENS[nm][0][0] == 0 for nm in POINT), "Rot12, Rot23, Par, TRev all fix the origin site (0,0,0,0): they lie in its stabiliser")
ok(all(len({sig[x] for x in range(ns) if v61.SITES[x][0] == t}) == 8 and all(v61.SITES[sig[x]][0] == (GENS[nm][3][1][0] * t) % 6
       for x in range(ns) if v61.SITES[x][0] == t) for nm in POINT for t in range(6) for sig in [GENS[nm][0]]),
   "each point generator maps time slices to time slices (t -> s_0 t mod 6)")
# corollary for MAP_SPEC sec. 4.2: a translation-invariant integer site-charge vector k is constant, and 48 k_0 = 2 has no integer root
ok(Fr(2, 48).denominator != 1, "MAP_SPEC 4.2: a site-charge vector k invariant under the v61 translations is constant; sum k = 2 "
   "would need k_0 = 1/24, not an integer, so no translation-invariant localisation of a charge-2 source exists")

# ----------------------------------------------------------------------------- Part C: twisted invariants
print("== Part C: twisted invariant insertions U Gamma U^-1 = eps * chi * Gamma (exact, 16-dim Hermitian Clifford basis) ==")
BASIS = {"1": EYE, "g5": g5}
for mu in range(4):
    BASIS[f"g{mu}"] = gam[mu]
for mu in range(4):
    BASIS[f"i g5 g{mu}"] = msc(mm(g5, gam[mu]), I_)
for mu in range(4):
    for nu in range(mu + 1, 4):
        BASIS[f"i g{mu} g{nu}"] = msc(mm(gam[mu], gam[nu]), I_)
NAMES = list(BASIS)
ok(len(NAMES) == 16 and all(dag(B) == B and mm(B, B) == EYE for B in BASIS.values()), "16 Hermitian Clifford basis elements, each squaring to 1")
ok(all(tr(mm(BASIS[a], BASIS[b])) == (C(4) if a == b else ZERO) for a in NAMES for b in NAMES), "trace-orthogonal: tr(B_a B_b) = 4 delta_ab (a basis of Herm(4) over R)")


def coords(X):
    out = []
    for a in NAMES:
        z = tr(mm(BASIS[a], X))
        assert z.im == 0, "non-real coordinate"
        out.append(z.re / 4)
    return out


def action_matrix(U, Uinv):
    cols = [coords(mm(mm(U, BASIS[a]), Uinv)) for a in NAMES]
    return [[cols[j][i] for j in range(16)] for i in range(16)]


def nullspace(rows, n):
    rows = [list(r) for r in rows]
    piv_cols, rk = [], 0
    for col in range(n):
        p = next((i for i in range(rk, len(rows)) if rows[i][col] != 0), None)
        if p is None:
            continue
        rows[rk], rows[p] = rows[p], rows[rk]
        pv = rows[rk][col]
        rows[rk] = [v / pv for v in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][col] != 0:
                f = rows[i][col]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[rk])]
        piv_cols.append(col)
        rk += 1
    free = [c for c in range(n) if c not in piv_cols]
    basis = []
    for fcol in free:
        v = [Fr(0)] * n
        v[fcol] = Fr(1)
        for i, pc in enumerate(piv_cols):
            v[pc] = -rows[i][fcol]
        basis.append(v)
    return basis


ACT = {nm: action_matrix(U, Uinv) for nm, (_, U, Uinv, _) in GENS.items()}
PI_P = {nm: int(det_R(*GENS[nm][3]) == -1) for nm in GENS}       # tie character: spatial orientation reversal
PI_T = {nm: int(GENS[nm][3][1][0] == -1) for nm in GENS}         # tie character: time reversal


def fixed_space(chi_of):
    rows = []
    for nm in GENS:
        f = EPS[nm] * chi_of(nm)
        A = ACT[nm]
        for i in range(16):
            rows.append([f * A[i][j] - (1 if i == j else 0) for j in range(16)])
    return nullspace(rows, 16)


def show(vecs):
    return " + ".join("{" + ", ".join(f"{c}*{NAMES[j]}" if c != 1 else NAMES[j] for j, c in enumerate(v) if c) + "}" for v in vecs) or "{0}"


untw_rot = nullspace([[ACT[nm][i][j] - (1 if i == j else 0) for j in range(16)] for nm in ("Rot12", "Rot23") for i in range(16)], 16)
ok(sorted(NAMES[next(j for j, c in enumerate(v) if c)] for v in untw_rot) == sorted(["1", "g5", "g0", "i g5 g0"]),
   f"reference: the proper cubic rotations alone fix exactly span{{1, g5, g0, i g5 g0}} (dim {len(untw_rot)}); vectors and pseudovectors die")
EXPECT = {
    "R-even sources (any tie)": (lambda nm: 1, ["g5"]),
    "R-odd, untied (chi = 1)": (lambda nm: 1, ["g5"]),
    "R-odd, tied to spatial inversion (chi = det R)": (lambda nm: (-1) ** PI_P[nm], ["g0"]),
    "R-odd, tied to time reversal (chi = s_0)": (lambda nm: (-1) ** PI_T[nm], ["i g5 g0"]),
    "R-odd, tied to every antisymmetry (chi = eps)": (lambda nm: (-1) ** (PI_P[nm] + PI_T[nm]), ["1"]),
}
RESULTS = {}
for label, (chi, expect) in EXPECT.items():
    fs = fixed_space(chi)
    names = [NAMES[next(j for j, c in enumerate(v) if c)] for v in fs]
    ok(len(fs) == 1 and names == expect and sum(1 for c in fs[0] if c) == 1,
       f"{label}: matter factor = span{{{', '.join(names)}}} (dim {len(fs)}) {show(fs)}")
    RESULTS[label] = names[0]

# ----------------------------------------------------------------------------- Part C2: all site-diagonal insertions
print("== Part C2: ALL site-diagonal Hermitian insertions D = sum_x e_x (x) D_x (48 x 16 = 768 real dims), exact orbit computation ==")
SP = {}
for nm in GENS:
    A, col = ACT[nm], []
    for j in range(16):
        nz = [(i, A[i][j]) for i in range(16) if A[i][j] != 0]
        if len(nz) != 1 or abs(nz[0][1]) != 1:
            ok(False, f"{nm}: conjugation is not a signed permutation of the Clifford basis")
        col.append((nz[0][0], int(nz[0][1])))
    SP[nm] = col
ok(True, "every generator acts on the 768-dim site-diagonal basis {e_x (x) B_a} by a signed permutation")


def site_diag_fixed(chi):
    """dim and supports of {D : eps chi rho D rho^-1 = D for all generators}; v_{(sig x, pi a)} = eps chi s_a v_{(x,a)}."""
    val, dims, supports = {}, 0, []
    for root in itertools.product(range(ns), range(16)):
        if root in val:
            continue
        val[root], stack, members, consistent = 1, [root], [root], True
        while stack:
            x, a = stack.pop()
            for nm in GENS:
                i, s = SP[nm][a]
                tgt, f = (GENS[nm][0][x], i), EPS[nm] * chi(nm) * s
                want = f * val[(x, a)]
                if tgt not in val:
                    val[tgt] = want
                    stack.append(tgt)
                    members.append(tgt)
                elif val[tgt] != want:
                    consistent = False
        if consistent:
            dims += 1
            supports.append(sorted({NAMES[a] for _, a in members}))
            ok(len(members) == 48 and all(val[m] == 1 for m in members),
               f"  consistent orbit: {supports[-1]} on all 48 sites with equal coefficients (site-uniform)")
    return dims, supports


for label, (chi, expect) in EXPECT.items():
    dims, sup = site_diag_fixed(chi)
    ok(dims == 1 and sup == [expect], f"{label}: the 768-dim site-diagonal space has fixed space of dim {dims} = span{{1 (x) {expect[0]}}}")

# ----------------------------------------------------------------------------- Part D: lower bound for the full group
print("== Part D: lower bound for the FULL group of local covariant (anti)symmetries ==")
ok(m_on != 0 and all(x != y for x, y in terms),
   "on-site block of h(theta) is m g5 for all theta with m != 0: every rho in the full group has rho_x g5 rho_x^-1 = eps g5 "
   "(proof in RESULT.md), so 1 x g5 is twisted-invariant under the full group; 1 x 1 is invariant under any conjugation")
ok(RESULTS["R-odd, untied (chi = 1)"] == "g5" and RESULTS["R-odd, tied to every antisymmetry (chi = eps)"] == "1",
   "upper (G0) and lower (full group) bounds coincide for the untied and eps-tied cases: the classification there holds for the full group")
ok(mm(g5, BASIS["g5"]) == EYE and mm(g5, BASIS["1"]) == g5 and mm(g5, BASIS["g0"]) == mm(g5, gam[0])
   and mm(g5, BASIS["i g5 g0"]) == msc(gam[0], I_),
   "D-language dictionary (h = g5 (D - M), so Gamma_D = g5 Gamma_h): g5 -> 1 (mass shift), 1 -> g5, g0 -> g5 g0, i g5 g0 -> i g0")

# ----------------------------------------------------------------------------- summary
src_even, src_odd = 2, 2      # Pol^{1,1}(H8)^{A5} over R: {|P3 y|^2, |P5 y|^2} even, {y* X y, y* iY y} odd; certified by s1.map_spec
print("== Summary ==")
for label in list(EXPECT)[1:]:
    print(f"     (1,1) class, site-diagonal matter, {label}: dim = {src_even}*1 + {src_odd}*1 = {src_even + src_odd}; "
          f"basis = {{|P3y|^2 g5, |P5y|^2 g5, (y*Xy) {RESULTS[label]}, (y*iYy) {RESULTS[label]}}}")
print(f"ALL CHECKS PASSED ({N_OK} checks)")
