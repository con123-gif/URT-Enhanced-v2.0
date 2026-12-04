#!/usr/bin/env python3
"""P1.2b (lane s1): link-dressed nearest-neighbour deformations of the archived v61 hop terms that are twisted-invariant
under the verified lattice (anti)symmetries, for every source tie.

Part A  exact Gaussian-rational term model of h(theta) = (1 x g5)(D_W(e^{i theta}) - M), built from the archived
        Newton_Cathedral_Full_v61.py (imported, not copied; R_EXACT, M_EXACT unmodified); float cross-check against
        v61.wilson_operator_from_links (same model as check s1.v61_site_matter_factor).
Part B  generators.  G0 = the 8 generators of P1.2a (4 translations, 2 quarter turns, spatial inversion, time reversal),
        plus 3 SLICE translations (shift only the t = 0 slice by e_k; spinor factor 1).  Every generator is verified
        EXACTLY on all 1056 link terms; G1 = <G0, slice translations>.  The exact link map (l, cj) -> (l', cj', q) is kept.
Part C  the deformation space  dh(theta) = sum_l [ e^{i theta_l} g5 Gam_l at block (x_l, y_l) + h.c. ],  Gam_l in M4(C):
        528 x 32 = 16896 real dimensions.  Hypothesis L: rho dh(theta) rho^-1 = eps chi dh(theta') for every generator.
        Each generator acts by a signed permutation of the real basis {e_l (x) B_a, e_l (x) i B_a}; exact signed-orbit
        computation of the fixed space for each of the four tie characters chi, for G0 and for G1.
Part D  independent checks: (1) the dimension per link orbit again, by Frobenius reciprocity (Schreier generators of
        the stabiliser of a base link, Burnside character average, exact); (2) every basis vector rebuilt as a
        192 x 192 operator and checked against rho dh(theta) rho^-1 = eps chi dh(theta') at non-flat links (float);
        (3) the four native hop pieces (spatial/temporal kinetic and Wilson) decomposed in the chi = 1 space.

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
spec = importlib.util.spec_from_file_location("v61_s1_p12b", SRC)
v61 = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = v61
spec.loader.exec_module(v61)

N_OK = 0
N_QUIET = 0


def ok(cond, msg, quiet=False):
    global N_OK, N_QUIET
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)
    if quiet:
        N_QUIET += 1
    else:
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
UNITS = [C(1), C(0, 1), C(-1), C(0, -1)]          # i^q, q = 0..3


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
NL = ns * nd
ok((ns, nd, NL, v61.NT, v61.NS) == (48, 11, 528, 6, 2), "48 sites = 6 time slices x 2^3, 11 directions (3 spatial + 8 temporal), 528 links")
ok(all(d[0] == 1 for d in DIRS[3:]) and sorted(tuple(v % 2 for v in d[1:]) for d in DIRS[3:]) == sorted(itertools.product((0, 1), repeat=3)),
   "the 8 temporal directions are t -> t+1 with every spatial offset s in (Z/2)^3: each site hops to ALL 8 sites of the next slice")
ok(all(madd(mm(gam[mu], gam[nu]), mm(gam[nu], gam[mu])) == msc(EYE, C(2 if mu == nu else 0)) for mu in range(4) for nu in range(4)),
   "Clifford relations {g_mu, g_nu} = 2 delta for the archived gamma matrices")
ok(g5 == msc(mm(mm(gam[0], gam[1]), mm(gam[2], gam[3])), NEG) and dag(g5) == g5, "gamma_5 = -g0 g1 g2 g3, Hermitian")
m_on = 3 * r + 1 - Mw
ok(m_on != 0 and r != 0, f"on-site coefficient m = 3R + 1 - M = {m_on} != 0 and R = {r} != 0 (exact)")
half, sixteenth = C(Fr(1, 2)), C(Fr(1, 16))
rI = msc(EYE, C(r))


def fwd(d):
    return msc(madd(gam[d + 1], msc(rI, NEG)), half) if d < 3 else msc(madd(gam[0], msc(EYE, NEG)), sixteenth)


def bwd(d):
    return msc(madd(msc(gam[d + 1], NEG), msc(rI, NEG)), half) if d < 3 else msc(madd(msc(gam[0], NEG), msc(EYE, NEG)), sixteenth)


LINK_X = [l // nd for l in range(NL)]
LINK_D = [l % nd for l in range(NL)]
LINK_Y = [IDX[v61.periodic_shift(SITES[l // nd], DIRS[l % nd])] for l in range(NL)]
LINK_SIGN = [v61.antiperiodic_sign(SITES[l // nd], DIRS[l % nd]) for l in range(NL)]

terms = {}          # (x, y) -> list of (link, cj, T): block_xy(h) = sum T e^{+i theta_link} (cj=0) or e^{-i theta_link} (cj=1)
for d, disp in enumerate(DIRS):
    rev = tuple(-v for v in disp)
    for x, site in enumerate(SITES):
        y = IDX[v61.periodic_shift(site, disp)]
        z = IDX[v61.periodic_shift(site, rev)]
        terms.setdefault((x, y), []).append((x * nd + d, 0, mm(g5, msc(fwd(d), C(v61.antiperiodic_sign(site, disp))))))
        terms.setdefault((x, z), []).append((z * nd + d, 1, mm(g5, msc(bwd(d), C(v61.antiperiodic_sign(site, rev))))))
ONSITE = mm(g5, msc(EYE, C(m_on)))
ok(all(x != y for x, y in terms) and sum(len(v) for v in terms.values()) == 2 * NL,
   "1056 = 2 x 528 link terms, none site-diagonal; link l = (x, d) has e^{+i theta_l} at block (x, x+d) and e^{-i theta_l} at (x+d, x)")
ok(all(any(L == l and cj == 0 for L, cj, _ in terms[(LINK_X[l], LINK_Y[l])]) and any(L == l and cj == 1 for L, cj, _ in terms[(LINK_Y[l], LINK_X[l])])
       for l in range(NL)), "link bookkeeping: forward term of l at (x_l, y_l), backward term at (y_l, x_l), for all 528 links")
ok(all(T == dag(T2) for (x, y), lst in terms.items() for l, cj, T in lst if cj == 0 for (l2, cj2, T2) in terms[(y, x)] if l2 == l and cj2 == 1),
   "Hermiticity term by term: backward term of every link = adjoint of its forward term (antiperiodic signs included)")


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


theta_flat = np.zeros(NL)
theta_det = np.array([((l + 1) * 3) % 17 / 7.0 for l in range(NL)])      # deterministic, non-flat (as in Q53 / P1.2a)
for nm, th in (("flat", theta_flat), ("deterministic non-flat", theta_det)):
    err = np.abs(h_model(th) - h_v61(th)).max()
    ok(err < 1e-13, f"exact term model == archived v61 kernel (1 x g5)(D_W - M) at {nm} links (max diff {err:.1e})")

# ----------------------------------------------------------------------------- Part B: generators
print("== Part B: generators, each verified exactly on all 1056 link terms ==")


def inverse_if_scaled_unitary(U):
    P = mm(U, dag(U))
    c = P[0][0]
    ok(P == msc(EYE, c) and c.im == 0 and c.re > 0, f"  U U^dagger = {c.re} * 1 (scaled unitary)")
    return msc(dag(U), C(1 / c.re))


def signed_perm(U, Uinv):
    pi, s = [], []
    for mu in range(4):
        W = mm(mm(U, gam[mu]), Uinv)
        hit = [(nu, sg) for nu in range(4) for sg in (1, -1) if W == msc(gam[nu], C(sg))]
        ok(len(hit) == 1, f"  U g{mu} U^-1 = {'+' if hit and hit[0][1] > 0 else '-'}g{hit[0][0] if hit else '?'}", quiet=True)
        pi.append(hit[0][0])
        s.append(hit[0][1])
    return pi, s


def point_site_map(pi, s):
    ok(pi[0] == 0, "  time axis preserved", quiet=True)
    sig = []
    for (t, *x) in SITES:
        new = [0, 0, 0, 0]
        new[0] = (s[0] * t) % v61.NT
        for k in (1, 2, 3):
            new[pi[k]] = x[k - 1] % v61.NS
        sig.append(IDX[tuple(new)])
    ok(sorted(sig) == list(range(ns)), "  site map is a bijection", quiet=True)
    return sig


def translation_map(shift):
    return [IDX[v61.periodic_shift(site, shift)] for site in SITES]


def slice_translation_map(k, t0=0):
    sh = tuple(1 if i == k else 0 for i in range(4))
    return [IDX[v61.periodic_shift(site, sh)] if site[0] == t0 else IDX[site] for site in SITES]


def verify(name, sig, U, Uinv):
    conj = lambda A: mm(mm(U, A), Uinv)
    img = conj(ONSITE)
    eps = 1 if img == ONSITE else (-1 if img == msc(ONSITE, NEG) else 0)
    ok(eps != 0, f"  on-site: U (m g5) U^-1 = {eps:+d} m g5, so eps = {eps:+d}", quiet=True)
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
    ok(len(mapping) == 2 * NL and len({(a, b) for a, b, _ in mapping.values()}) == 2 * NL,
       f"{name}: eps = {eps:+d}; every one of the 1056 link terms maps EXACTLY to eps * (unit phase) * a link term, bijectively")
    aff = {}
    for (l, cj), (l2, cj2, q) in mapping.items():
        s_in, s_out = (1 if cj == 0 else -1), (1 if cj2 == 0 else -1)
        entry = (l, s_in * s_out, (s_out * q) % 4)          # theta'_{l2} = sign*theta_l + quarter*pi/2
        if aff.setdefault(l2, entry) != entry:
            ok(False, f"  inconsistent affine image for link {l2}")
    ok(len(aff) == NL, "  induced link map theta -> theta' is a consistent affine bijection", quiet=True)
    rho, rinv = rho_mats(sig, U, Uinv)
    thp = theta_image(aff, theta_det)
    err = np.abs(rho @ h_v61(theta_det) @ rinv - eps * h_v61(thp)).max()
    ok(err < 1e-12, f"  float check on the archived operator at non-flat links: |rho h(theta) rho^-1 - ({eps:+d}) h(theta')| = {err:.1e}")
    return eps, mapping, aff


def rho_mats(sig, U, Uinv):
    rho = np.zeros((4 * ns, 4 * ns), complex)
    rinv = np.zeros((4 * ns, 4 * ns), complex)
    Un, Uin = tonp(U), tonp(Uinv)
    for x in range(ns):
        rho[4 * sig[x]:4 * sig[x] + 4, 4 * x:4 * x + 4] = Un
        rinv[4 * x:4 * x + 4, 4 * sig[x]:4 * sig[x] + 4] = Uin
    return rho, rinv


def theta_image(aff, th):
    thp = np.zeros(NL)
    for l2, (l, sg, q) in aff.items():
        thp[l2] = sg * th[l] + q * np.pi / 2
    return thp


GENS = {}
for k in (1, 2, 3):
    GENS[f"T_e{k}"] = (translation_map(tuple(1 if i == k else 0 for i in range(4))), EYE, EYE, ([0, 1, 2, 3], [1, 1, 1, 1]))
GENS["T_t"] = (translation_map((1, 0, 0, 0)), EYE, EYE, ([0, 1, 2, 3], [1, 1, 1, 1]))
POINT = {
    "Rot12": madd(EYE, mm(gam[1], gam[2])),        # quarter turn in the (x1, x2) plane
    "Rot23": madd(EYE, mm(gam[2], gam[3])),        # quarter turn in the (x2, x3) plane
    "Par": gam[0],                                 # spatial inversion
    "TRev": mm(mm(gam[1], gam[2]), gam[3]),        # time reversal t -> -t
}
for nm, U in POINT.items():
    Uinv = inverse_if_scaled_unitary(U)
    pi, s = signed_perm(U, Uinv)
    GENS[nm] = (point_site_map(pi, s), U, Uinv, (pi, s))
G0_NAMES = list(GENS)
for k in (1, 2, 3):
    GENS[f"S0_e{k}"] = (slice_translation_map(k), EYE, EYE, ([0, 1, 2, 3], [1, 1, 1, 1]))
G1_NAMES = list(GENS)
ok(all(sorted(GENS[nm][0]) == list(range(ns)) for nm in G1_NAMES), "all 11 site maps are bijections of the 48 sites")
EPS, MAP, AFF = {}, {}, {}
for nm, (sig, U, Uinv, ps) in GENS.items():
    print(f"-- verify {nm}")
    EPS[nm], MAP[nm], AFF[nm] = verify(nm, sig, U, Uinv)
ok(all(EPS[f"S0_e{k}"] == 1 and all(q == 0 for (_, _, q) in MAP[f"S0_e{k}"].values()) for k in (1, 2, 3)),
   "slice translations: eps = +1 and no phases (q = 0 on every term): genuine local covariant symmetries of the archived family, NOT in G0")


def det_R(pi, s):
    perm = [pi[k] - 1 for k in (1, 2, 3)]
    inv = sum(1 for a in range(3) for b in range(a + 1, 3) if perm[a] > perm[b])
    return (-1) ** inv * s[1] * s[2] * s[3]


for nm, (sig, U, Uinv, (pi, s)) in GENS.items():
    ok(EPS[nm] == s[0] * det_R(pi, s), f"{nm}: eps = s_0 det R", quiet=True)
ok(True, "eps = s_0 * det R on all 11 generators")


# link classes: spatial, and temporal by Hamming weight of the spatial offset (mod 2)
def link_class(l):
    d = LINK_D[l]
    if d < 3:
        return "spatial"
    return f"temporal w={sum(v % 2 for v in DIRS[d][1:])}"


CLASSES = ["spatial", "temporal w=0", "temporal w=1", "temporal w=2", "temporal w=3"]


def link_orbits(names):
    seen, orbs = set(), []
    for l0 in range(NL):
        if l0 in seen:
            continue
        orb, stack = {l0}, [l0]
        while stack:
            l = stack.pop()
            for nm in names:
                l2 = MAP[nm][(l, 0)][0]
                if l2 not in orb:
                    orb.add(l2)
                    stack.append(l2)
        seen |= orb
        orbs.append(sorted(orb))
    return orbs


ORB0 = link_orbits(G0_NAMES)
ORB1 = link_orbits(G1_NAMES)
ok(sorted((len(o), link_class(o[0])) for o in ORB0) == sorted([(144, "spatial"), (48, "temporal w=0"), (144, "temporal w=1"), (144, "temporal w=2"), (48, "temporal w=3")])
   and all(len({link_class(l) for l in o}) == 1 for o in ORB0),
   "G0 has 5 link orbits: spatial (144) and temporal by Hamming weight w of the offset: w=0 (48), w=1 (144), w=2 (144), w=3 (48)")
ok(sorted(len(o) for o in ORB1) == [144, 384] and {link_class(o[0]) == "spatial" for o in ORB1 if len(o) == 144} == {True},
   "G1 has 2 link orbits: the 144 spatial links and ALL 384 temporal links (the slice translations merge the Hamming classes)")

# ----------------------------------------------------------------------------- Part C: deformation space
print("== Part C: the link-dressed deformation space (528 x 32 = 16896 real dims) and its twisted-fixed spaces ==")
BASIS = {"1": EYE, "g5": g5}
for mu in range(4):
    BASIS[f"g{mu}"] = gam[mu]
for mu in range(4):
    BASIS[f"i g5 g{mu}"] = msc(mm(g5, gam[mu]), I_)
for mu in range(4):
    for nu in range(mu + 1, 4):
        BASIS[f"i g{mu} g{nu}"] = msc(mm(gam[mu], gam[nu]), I_)
NAMES = list(BASIS)
NB = len(NAMES)
ok(NB == 16 and all(dag(B) == B and mm(B, B) == EYE for B in BASIS.values())
   and all(tr(mm(BASIS[a], BASIS[b])) == (C(4) if a == b else ZERO) for a in NAMES for b in NAMES),
   "16 Hermitian Clifford elements B_a, B_a^2 = 1, tr(B_a B_b) = 4 delta: {B_a, i B_a} is a real basis of M4(C) (32 dims)")
C5 = []
for a in NAMES:
    W = mm(mm(g5, BASIS[a]), g5)
    C5.append(1 if W == BASIS[a] else (-1 if W == msc(BASIS[a], NEG) else 0))
ok(all(c != 0 for c in C5), "g5 B_a g5 = +-B_a for every a")


def clifford_action(U, Uinv):
    out = []
    for a in NAMES:
        W = mm(mm(U, BASIS[a]), Uinv)
        hit = [(j, sg) for j, b in enumerate(NAMES) for sg in (1, -1) if W == msc(BASIS[b], C(sg))]
        ok(len(hit) == 1, "  conjugation is a signed permutation of the Clifford basis", quiet=True)
        out.append(hit[0])
    return out


CACT = {nm: clifford_action(U, Uinv) for nm, (_, U, Uinv, _) in GENS.items()}
ok(True, "every generator acts on the Clifford basis by a signed permutation (exact)")
PHASE = [(1, 0), (1, 1), (-1, 0), (-1, 1)]       # i^k = sign * i^p  for k = 0..3


def gen_action(nm, chi):
    """Signed permutation of the 16896 real basis vectors (l, a, p) <-> Gam_l = i^p B_a, for Phi_g with twist chi:
    (l,0) -> (l2, 0, q):  Gam_{l2} = chi i^{-q} U Gam_l U^-1
    (l,0) -> (l2, 1, q):  Gam_{l2} = chi i^{+q} g5 (U Gam_l U^-1)^dagger g5
    Returns arrays tgt[idx], fac[idx] with Phi_g e_idx = fac * e_tgt."""
    tgt = np.zeros(NL * NB * 2, dtype=np.int64)
    fac = np.zeros(NL * NB * 2, dtype=np.int64)
    for l in range(NL):
        l2, cj2, q = MAP[nm][(l, 0)]
        for a in range(NB):
            a2, s = CACT[nm][a]
            for p in (0, 1):
                if cj2 == 0:
                    sg, p2 = PHASE[(p - q) % 4]
                    f = chi * s * sg
                else:
                    sg, p2 = PHASE[(q - p) % 4]
                    f = chi * s * sg * C5[a2]
                idx = (l * NB + a) * 2 + p
                tgt[idx] = (l2 * NB + a2) * 2 + p2
                fac[idx] = f
    return tgt, fac


PI_P = {nm: int(det_R(*GENS[nm][3]) == -1) for nm in GENS}
PI_T = {nm: int(GENS[nm][3][1][0] == -1) for nm in GENS}
TIES = {
    "chi = 1 (R-even sources, any tie; R-odd untied)": lambda nm: 1,
    "chi = det R (R-odd, tied to spatial inversion)": lambda nm: (-1) ** PI_P[nm],
    "chi = s_0 (R-odd, tied to time reversal)": lambda nm: (-1) ** PI_T[nm],
    "chi = eps (R-odd, tied to every antisymmetry)": lambda nm: (-1) ** (PI_P[nm] + PI_T[nm]),
}
TIE_SHORT = dict(zip(TIES, ["1", "detR", "s0", "eps"]))
ACTS = {(nm, t): gen_action(nm, TIES[t](nm)) for nm in G1_NAMES for t in TIES}
for key, (tg, fc) in ACTS.items():
    if sorted(tg.tolist()) != list(range(NL * NB * 2)) or not np.all(np.abs(fc) == 1):
        ok(False, f"{key}: not a signed permutation")
ok(True, "for every generator and every tie, Phi_g is a signed permutation of the 16896 real basis vectors")


def fixed_space(names, tie):
    """exact signed-orbit computation: returns list of (members dict idx -> +-1) for consistent orbits."""
    n = NL * NB * 2
    val = np.zeros(n, dtype=np.int64)
    out = []
    acts = [ACTS[(nm, tie)] for nm in names]
    for root in range(n):
        if val[root] != 0:
            continue
        val[root] = 1
        stack, members, consistent = [root], [root], True
        while stack:
            i = stack.pop()
            for tg, fc in acts:
                j, want = tg[i], fc[i] * val[i]
                if val[j] == 0:
                    val[j] = want
                    stack.append(j)
                    members.append(j)
                elif val[j] != want:
                    consistent = False
        if consistent:
            out.append({int(m): int(val[m]) for m in members})
    return out


def idx_split(i):
    return i // (2 * NB), (i // 2) % NB, i % 2


def describe(vec):
    """Gam at the first link of the orbit, as a string; and the link class."""
    links = sorted({idx_split(i)[0] for i in vec})
    l0 = links[0]
    comp = []
    for i, v in sorted(vec.items()):
        l, a, p = idx_split(i)
        if l == l0:
            comp.append(f"{'+' if v > 0 else '-'}{'i ' if p else ''}{NAMES[a]}")
    return link_class(l0), l0, " ".join(comp), len(links)


RES = {}
for gname, names in (("G0", G0_NAMES), ("G1", G1_NAMES)):
    for tie in TIES:
        fs = fixed_space(names, tie)
        RES[(gname, tie)] = fs
        per = {c: [] for c in CLASSES}
        for v in fs:
            cls, l0, txt, nlinks = describe(v)
            per[cls].append(txt)
        print(f"-- {gname}, {tie}: dim = {len(fs)}")
        for c in CLASSES:
            if per[c]:
                print(f"     {c:13s} ({len(per[c])}): " + " | ".join(per[c]))

# ----------------------------------------------------------------------------- expected tables (exact)
# Each fixed vector is site/link-uniform on a link orbit up to signs; at the base link of the orbit it equals the listed
# Clifford combination (D-language, Gam_l, forward term e^{+i theta_l} g5 Gam_l).
DIMS0 = {t: len(RES[("G0", t)]) for t in TIES}
DIMS1 = {t: len(RES[("G1", t)]) for t in TIES}
print("   dims under G0:", {TIE_SHORT[t]: DIMS0[t] for t in TIES}, " under G1:", {TIE_SHORT[t]: DIMS1[t] for t in TIES})


def per_class(gname, tie):
    out = {c: 0 for c in CLASSES}
    for v in RES[(gname, tie)]:
        out[describe(v)[0]] += 1
    return out


# ----------------------------------------------------------------------------- Part D1: Frobenius reciprocity cross-check
print("== Part D1: independent dimension count by Frobenius reciprocity (stabiliser of a base link, Burnside average) ==")


def frobenius_dim(names, tie, orbit):
    """dim of the fixed space supported on one link orbit = average trace of the stabiliser image on the 32-dim slot."""
    l0 = orbit[0]
    acts = {nm: ACTS[(nm, tie)] for nm in names}

    def slot_map(nm, l):
        tg, fc = acts[nm]
        base = l * 2 * NB
        out = []
        for j in range(2 * NB):
            t = int(tg[base + j])
            out.append((t // (2 * NB), t % (2 * NB), int(fc[base + j])))
        return out          # list over local index j: (target link, target local index, sign)

    # transversal: for each link l in the orbit, a signed perm from slot l0 to slot l (local idx -> (idx, sign))
    trans = {l0: [(j, 1) for j in range(2 * NB)]}
    stack = [l0]
    while stack:
        l = stack.pop()
        for nm in names:
            sm = slot_map(nm, l)
            l2 = sm[0][0]
            if l2 not in trans:
                trans[l2] = [(sm[j][1], sm[j][2] * s) for (j, s) in trans[l]]
                stack.append(l2)
    ok(sorted(trans) == orbit, "  transversal covers the link orbit", quiet=True)
    sch = set()
    for l in orbit:
        for nm in names:
            sm = slot_map(nm, l)
            l2 = sm[0][0]
            ok(all(e[0] == l2 for e in sm), "  a generator maps a whole slot to one slot", quiet=True)
            img = [(sm[j][1], sm[j][2] * s) for (j, s) in trans[l]]          # l0 -> l -> l2
            inv2 = {jj: (j, s) for j, (jj, s) in enumerate(trans[l2])}       # slot l2 -> l0
            elt = tuple((inv2[jj][0], inv2[jj][1] * s) for (jj, s) in img)
            sch.add(elt)
    ident = tuple((j, 1) for j in range(2 * NB))
    grp, frontier = {ident}, [ident]
    while frontier:
        new = []
        for a in frontier:
            for g in sch:
                b = tuple((g[a[j][0]][0], g[a[j][0]][1] * a[j][1]) for j in range(2 * NB))
                if b not in grp:
                    grp.add(b)
                    new.append(b)
        frontier = new
    total = sum(sum(s for j, (jj, s) in enumerate(g) if jj == j) for g in grp)
    ok(total % len(grp) == 0, "  Burnside average is an integer", quiet=True)
    return total // len(grp), len(grp)


for gname, names, orbs in (("G0", G0_NAMES, ORB0), ("G1", G1_NAMES, ORB1)):
    for tie in TIES:
        fs = RES[(gname, tie)]
        for orb in orbs:
            so = set(orb)
            n_orbit_method = sum(1 for v in fs if idx_split(next(iter(v)))[0] in so)
            n_frob, order = frobenius_dim(names, tie, orb)
            ok(n_frob == n_orbit_method,
               f"{gname}, {TIE_SHORT[tie]:4s}, {link_class(orb[0]):12s} orbit ({len(orb)} links): stabiliser image of order {order}, "
               f"Burnside dim = {n_frob} = signed-orbit dim")

# ----------------------------------------------------------------------------- Part D2: float rebuild of every basis vector
print("== Part D2: every basis vector rebuilt as a 192x192 operator; rho dh(theta) rho^-1 = eps chi dh(theta') (float) ==")
BNP = [tonp(BASIS[a]) for a in NAMES]


def dh_from_gam(gams, theta):
    out = np.zeros((4 * ns, 4 * ns), complex)
    for l, G in gams.items():
        x, y = LINK_X[l], LINK_Y[l]
        A = g5_np @ G
        out[4 * x:4 * x + 4, 4 * y:4 * y + 4] += np.exp(1j * theta[l]) * A
        out[4 * y:4 * y + 4, 4 * x:4 * x + 4] += np.exp(-1j * theta[l]) * A.conj().T
    return out


def vec_to_gams(vec):
    gams = {}
    for i, v in vec.items():
        l, a, p = idx_split(i)
        gams.setdefault(l, np.zeros((4, 4), complex))
        gams[l] += v * (1j if p else 1) * BNP[a]
    return gams


RHO = {nm: rho_mats(GENS[nm][0], GENS[nm][1], GENS[nm][2]) for nm in G1_NAMES}
THP = {nm: theta_image(AFF[nm], theta_det) for nm in G1_NAMES}
worst, nvec = 0.0, 0
for gname, names in (("G1", G1_NAMES),):
    for tie in TIES:
        for vec in RES[(gname, tie)]:
            gams = vec_to_gams(vec)
            D0 = dh_from_gam(gams, theta_det)
            ok(np.abs(D0 - D0.conj().T).max() < 1e-13, "  dh Hermitian", quiet=True)
            for nm in names:
                rho, rinv = RHO[nm]
                lhs = rho @ D0 @ rinv
                rhs = EPS[nm] * TIES[tie](nm) * dh_from_gam(gams, THP[nm])
                worst = max(worst, np.abs(lhs - rhs).max())
            nvec += 1
ok(worst < 1e-12, f"all {nvec} G1 basis vectors (all ties) satisfy rho dh(theta) rho^-1 = eps chi dh(theta') for all 11 generators "
   f"at non-flat links (max residual {worst:.1e})")
# negative control: a deformation outside the fixed space must fail
bad = {0: BNP[NAMES.index("g5")]}
rho, rinv = RHO["T_e1"]
ok(np.abs(rho @ dh_from_gam(bad, theta_det) @ rinv - dh_from_gam(bad, THP["T_e1"])).max() > 1e-3,
   "negative control: a single-link deformation is NOT translation covariant (the check can fail)")

# ----------------------------------------------------------------------------- Part D3: native hop pieces
print("== Part D3: the four native hop pieces of v61 inside the chi = 1 space ==")


def apply_phi(vec, nm, tie):
    tg, fc = ACTS[(nm, tie)]
    out = {}
    for i, v in vec.items():
        out[int(tg[i])] = out.get(int(tg[i]), 0) + int(fc[i]) * v
    return {k: v for k, v in out.items() if v != 0}


def gam_vec(gfun):
    """exact coordinates (Fractions) of a configuration l -> Gam_l (exact 4x4) in the real basis."""
    vec = {}
    for l in range(NL):
        G = gfun(l)
        if G is None:
            continue
        for a, nmA in enumerate(NAMES):
            z = tr(mm(BASIS[nmA], G))
            for p, comp in ((0, z.re / 4), (1, z.im / 4)):
                if comp != 0:
                    vec[(l * NB + a) * 2 + p] = comp
    return vec


NATIVE = {
    "spatial kinetic  (Gam_l = g_k / 2)": lambda l: msc(gam[LINK_D[l] + 1], half) if LINK_D[l] < 3 else None,
    "spatial Wilson   (Gam_l = -1 / 2)": lambda l: msc(EYE, C(Fr(-1, 2))) if LINK_D[l] < 3 else None,
    "temporal kinetic (Gam_l = s_l g0 / 16)": lambda l: msc(gam[0], C(Fr(LINK_SIGN[l], 16))) if LINK_D[l] >= 3 else None,
    "temporal Wilson  (Gam_l = -s_l / 16)": lambda l: msc(EYE, C(Fr(-LINK_SIGN[l], 16))) if LINK_D[l] >= 3 else None,
}
NATV = {k: gam_vec(f) for k, f in NATIVE.items()}
tie1 = list(TIES)[0]
for k, vec in NATV.items():
    ok(all(apply_phi(vec, nm, tie1) == vec for nm in G1_NAMES), f"native piece {k} is fixed by all 11 generators with chi = 1 (exact)")
native_total = {}
for k, vec in NATV.items():
    for i, v in vec.items():
        native_total[i] = native_total.get(i, 0) + (v * r if "spatial Wilson" in k else v)
nat_from_terms = gam_vec(lambda l: msc(mm(g5, next(T for L, cj, T in terms[(LINK_X[l], LINK_Y[l])] if L == l and cj == 0)), ONE))
ok(native_total == nat_from_terms, "kinetic_s + R * Wilson_s + kinetic_t + Wilson_t reproduces every archived forward hop term (g5 T = Gam, exact)")


def in_span(vec, basis_vecs):
    """exact: vec is a combination of disjoint-support orbit vectors iff on each support it is proportional."""
    rest = dict(vec)
    for b in basis_vecs:
        sup = [i for i in b if i in rest]
        if not sup:
            continue
        c = Fr(rest[sup[0]]) / b[sup[0]]
        for i in b:
            if Fr(rest.get(i, 0)) != c * b[i]:
                return False
        for i in b:
            rest.pop(i, None)
    return not rest


for gname in ("G0", "G1"):
    fs = RES[(gname, tie1)]
    ok(all(in_span(v, fs) for v in NATV.values()), f"{gname}: the 4 native pieces lie in the chi = 1 fixed space (exact decomposition)")

# ----------------------------------------------------------------------------- the classification table (asserted)
print("== Classification (asserted) ==")
TABLE0 = {t: per_class("G0", t) for t in TIES}
TABLE1 = {t: per_class("G1", t) for t in TIES}
for t in TIES:
    print(f"   G0 {TIE_SHORT[t]:4s}: total {DIMS0[t]:2d}  per class {TABLE0[t]}")
for t in TIES:
    print(f"   G1 {TIE_SHORT[t]:4s}: total {DIMS1[t]:2d}  per class {TABLE1[t]}")
ok({TIE_SHORT[t]: DIMS0[t] for t in TIES} == {"1": 10, "detR": 10, "s0": 10, "eps": 10}
   and all(TABLE0[t] == {c: 2 for c in CLASSES} for t in TIES),
   "G0: every tie gives dim 10 = 2 (spatial) + 2 x 4 (one pair per temporal Hamming class w = 0, 1, 2, 3)")
ok({TIE_SHORT[t]: DIMS1[t] for t in TIES} == {"1": 4, "detR": 4, "s0": 4, "eps": 4},
   "G1: every tie gives dim 4 = 2 (spatial) + 2 (temporal); the slice translations remove the 6 Hamming-class-dependent directions")


def per_link_form(vec):
    """exact Gam_l for every link of the orbit as {a: Gaussian integer}; then test Gam_l = s_l * F(d_l) with s_l the
    archived antiperiodic sign and F a function of the direction alone. Returns F (dict d -> form) or None."""
    gl = {}
    for i, v in vec.items():
        l, a, p = idx_split(i)
        z = gl.setdefault(l, {})
        z[a] = z.get(a, 0) + (v * 1j if p else v)
    F = {}
    for l, z in gl.items():
        form = tuple(sorted((a, int(c.real) * LINK_SIGN[l] if isinstance(c, complex) else c * LINK_SIGN[l],
                             int(c.imag) * LINK_SIGN[l] if isinstance(c, complex) else 0) for a, c in z.items()))
        if F.setdefault(LINK_D[l], form) != form:
            return None
    return F


def form_str(form):
    parts = []
    for a, re_, im_ in form:
        coef = {(1, 0): "+", (-1, 0): "-", (0, 1): "+i ", (0, -1): "-i "}.get((re_, im_), f"+({re_}+{im_}i) ")
        parts.append(f"{coef}{NAMES[a]}")
    return " ".join(parts)


print("-- G1 basis, exact per-direction form Gam_l = s_l F(d_l) on every link of the orbit (s_l = archived antiperiodic sign):")
G1_TABLE = {}
for t in TIES:
    rows = []
    for vec in RES[("G1", t)]:
        F = per_link_form(vec)
        ok(F is not None, f"  G1 {TIE_SHORT[t]}: basis vector has the form s_l F(d_l)", quiet=True)
        dirs = sorted(F)
        spatial = dirs[0] < 3
        ok(all((d < 3) == spatial for d in dirs) and len(dirs) == (3 if spatial else 8), "  support is all spatial or all temporal directions", quiet=True)
        if spatial:
            txt = "spatial: " + ", ".join(f"d=e{d + 1}: {form_str(F[d])}" for d in dirs)
        else:
            uni = len({F[d] for d in dirs}) == 1
            ok(uni, f"  G1 {TIE_SHORT[t]}: temporal form is the same for all 8 temporal directions", quiet=True)
            txt = "temporal (all 8 offsets): " + form_str(F[dirs[0]])
        rows.append(txt)
        print(f"     {TIE_SHORT[t]:4s}  {txt}")
    G1_TABLE[TIE_SHORT[t]] = sorted(rows)
ok(True, "every G1 basis vector (all ties) is Gam_l = s_l F(d_l): site-uniform up to the archived antiperiodic sign, "
         "and the temporal form does not depend on the spatial offset")
EXPECT_TABLE = {
    "1": sorted(["spatial: d=e1: +1, d=e2: +1, d=e3: +1", "spatial: d=e1: +g1, d=e2: +g2, d=e3: +g3",
                 "temporal (all 8 offsets): +1", "temporal (all 8 offsets): +g0"]),
    "detR": sorted(["spatial: d=e1: +i i g5 g0, d=e2: +i i g5 g0, d=e3: +i i g5 g0", "spatial: d=e1: +i i g2 g3, d=e2: -i i g1 g3, d=e3: +i i g1 g2",
                    "temporal (all 8 offsets): +i g5", "temporal (all 8 offsets): +i i g5 g0"]),
    "s0": sorted(["spatial: d=e1: +i g0, d=e2: +i g0, d=e3: +i g0", "spatial: d=e1: +i i g0 g1, d=e2: +i i g0 g2, d=e3: +i i g0 g3",
                  "temporal (all 8 offsets): +i 1", "temporal (all 8 offsets): +i g0"]),
    "eps": sorted(["spatial: d=e1: +g5, d=e2: +g5, d=e3: +g5", "spatial: d=e1: +i g5 g1, d=e2: +i g5 g2, d=e3: +i g5 g3",
                   "temporal (all 8 offsets): +g5", "temporal (all 8 offsets): +i g5 g0"]),
}
SEEN = {k: v for k, v in G1_TABLE.items()}
if SEEN != EXPECT_TABLE:
    for k in SEEN:
        if SEEN[k] != EXPECT_TABLE.get(k):
            print("   table mismatch for", k, ":", SEEN[k])
ok(SEEN == EXPECT_TABLE, "G1 classification table (all four ties, every basis vector, exact) matches RESULT.md")

# chi = 1 under G1 is EXACTLY the span of the four native hop pieces
supp = [set(v) for v in NATV.values()]
ok(all(not (supp[i] & supp[j]) for i in range(4) for j in range(i + 1, 4)) and all(supp),
   "the 4 native pieces are non-zero with pairwise disjoint supports, hence linearly independent")
ok(DIMS1[tie1] == 4 and all(in_span(v, RES[("G1", tie1)]) for v in NATV.values()),
   "THEOREM (chi = 1, G1): the twisted-fixed link-dressed space is EXACTLY span{kinetic_s, Wilson_s, kinetic_t, Wilson_t} (4 = 4)")
wt = [k for k in NATV if k.startswith("temporal Wilson")][0]
for w in range(4):
    part = {i: v for i, v in NATV[wt].items() if link_class(idx_split(i)[0]) == f"temporal w={w}"}
    ok(part and all(apply_phi(part, nm, tie1) == part for nm in G0_NAMES) and in_span(part, RES[("G0", tie1)])
       and any(apply_phi(part, f"S0_e{k}", tie1) != part for k in (1, 2, 3)),
       f"the temporal Wilson piece restricted to Hamming class w={w} is G0-fixed (chi = 1) but NOT fixed by the slice translations")
ok(DIMS0[tie1] == 10 and DIMS1[tie1] == 4,
   "so under G0 alone the chi = 1 space has 6 directions beyond the native pieces (class-dependent temporal kinetic and Wilson "
   "coefficients: 2 x 4 - 2), and exactly these are removed by the verified slice translations")
# the on-site factor of P1.2a is unchanged by the slice translations (spinor factor 1, chi = 1 on them, site-uniform insertion)
ok(all(GENS[f"S0_e{k}"][1] == EYE and EPS[f"S0_e{k}"] == 1 and PI_P[f"S0_e{k}"] == 0 and PI_T[f"S0_e{k}"] == 0 for k in (1, 2, 3)),
   "slice translations have spinor factor 1, eps = +1, (s_0, det R) = (+1, +1): they fix every site-uniform insertion 1 (x) Gamma, "
   "so the P1.2a on-site factor is unchanged under G1")
# uniform link-phase directions: d/dphi h(theta_l + phi) on all temporal links, and on all spatial links of direction k
phase_t = gam_vec(lambda l: msc(madd(gam[0], msc(EYE, NEG)), C(0, Fr(LINK_SIGN[l], 16))) if LINK_D[l] >= 3 else None)
ok(all(T == mm(g5, msc(madd(gam[0], msc(EYE, NEG)), sixteenth * C(LINK_SIGN[l]))) for (x, y), lst in terms.items() for l, cj, T in lst
       if cj == 0 and LINK_D[l] >= 3),
   "d/dphi [e^{i(theta_l + phi)} T_l] at phi = 0 is i e^{i theta_l} T_l: on temporal links Gam_l = i s_l (g0 - 1)/16 (exact)")
TS = {TIE_SHORT[t]: t for t in TIES}
ok(in_span(phase_t, RES[("G1", TS["s0"])]) and not any(in_span(phase_t, RES[("G1", TS[k])]) for k in ("1", "detR", "eps")),
   "the uniform temporal link-phase direction (a constant temporal U(1) background: Polyakov-loop phase) lies in the "
   "time-reversal-tied space chi = s_0 and in no other tie's space")
for k in range(3):
    phase_s = gam_vec(lambda l, k=k: msc(madd(gam[k + 1], msc(rI, NEG)), C(0, Fr(1, 2))) if LINK_D[l] == k else None)
    ok(not any(in_span(phase_s, RES[("G1", t)]) for t in TIES),
       f"the uniform spatial link-phase direction along e{k + 1} (a constant spatial vector potential) lies in no tie's space")
g5g0 = mm(g5, gam[0])
ok(mm(gam[2], gam[3]) == mm(g5g0, gam[1]) and mm(gam[1], gam[3]) == msc(mm(g5g0, gam[2]), NEG) and mm(gam[1], gam[2]) == mm(g5g0, gam[3]),
   "exact: g2g3 = g5g0g1, g1g3 = -g5g0g2, g1g2 = g5g0g3, so the P-tied spatial pair is {g5g0, g5g0g_k} with Gam(e_k) = -g5g0g_k")
print(f"ALL CHECKS PASSED ({N_OK} reported checks, {N_QUIET} further inner assertions)")
