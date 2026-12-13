#!/usr/bin/env python3
"""P1.3 W18 (lane s1): FULL link reflection positivity of the P-tied p = 0 measure, executed. No cited lemma.

Setting (P1.3c Cor. 2 and P1.3e, cited, CI-certified there): after C13, at flat links, the P-tie on the p = 0 sector is
    X = A (x) 1 - r_t P- (x) T6 - r_t P+ (x) T6^-1,   A = a + e0 g5 g0,   P+- = (1 +- g0)/2,
on the 6-slice antiperiodic ring. In the v61 spinor basis every block is (2x2) (x) 1_2 (Part A), so the p = 0 sector is
two identical copies of a 2x2 ring ("one copy" below).
Measure: the Grassmann Gaussian exp(-psibar X psi), <Y> = Top[exp(-S) Y] / Top[exp(-S)] (ordering-independent).
Reflection (P1.3e's, fixed before computing): link reflection t -> 1 - t on the antiperiodic cover, planes 0|1 and 3|4,
positive half {1, 2, 3}; antilinear and ANTI-multiplicative (theta(XY) = theta(Y) theta(X)), on generators
    theta psi(t) = psibar(1 - t) g0,   theta psibar(t) = g0 psi(1 - t).
Full RP := the form B(Y, Y') = <Y theta(Y')> is Hermitian PSD on the WHOLE positive-half Grassmann algebra A+
(dim 2^12 = 4096 for one copy, 2^24 for the p = 0 sector). At degree 1 it is P1.3e's pair of one-particle forms.

Part A  native anchor: v61 gammas, v61 D_W - M on p = 0, and g5 g0 = (sigma3 sigma1) (x) 1_2.
Part B  symbolic split in the g0 eigenbasis (u, d, ubar, dbar): S = S+ + theta(S+) + C with
        -C = (r_t / 2) sum_beta beta theta(beta) over the four boundary generators, identically in (a, e0, r_t).
        Teeth: the eps-tie (Om = g5) violates theta(S+) = S-.
Part C  one copy, parametric over Q[a, e0, r_t] (python-flint fmpq_mpoly): E+ = exp(-S+), R = exp(-S- - C).
        All 16 x 4096 boundary-kernel entries satisfy M[K, Y'] = kappa (r_t/2)^|K| W[Y', K], W[Y, K] = Top+[E+ Y Phi_K],
        so Top[exp(-S) Y theta(Y')] = kappa sum_K (r_t/2)^|K| W[Y, K] W[Y', K]. W has a unitriangular 16 x 16 minor.
Part D  independent Wick cross-check (determinants of X^-1) of every entry with deg Y, deg Y' <= 3, at census points.
Part E  consequences: RP iff r_t >= 0 (all real a, e0); rank B = 16 for r_t != 0; an explicit negative vector at
        r_t < 0; the degree-1 restriction reproduces P1.3e's rank-2 PSD forms; the opposite factor order fails.
Part F  the p = 0 sector (two copies, 48 generators): hypotheses executed, the kernel identity checked for all 256
        boundary subsets on every Y' of degree <= 3 or >= 21, and the 256 x 256 unitriangular minor.

Exits non-zero on any failure. numpy + python-flint. No fitted or measured inputs; no random matrices.
"""
from __future__ import annotations

import importlib.util
import itertools
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np
import flint
from flint import fmpq, fmpq_mpoly_ctx

T_START = time.time()
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
SRC = REPO / "research_archive/2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py"
spec = importlib.util.spec_from_file_location("v61_s1_w18", SRC)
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


L = 6
M_V61 = Fr(v61.M_EXACT)
A0 = 1 - M_V61                                   # archived a = m - 3 r_s = 1 - M at c0 (P1.3a/P1.3d/P1.3e)

# ----------------------------------------------------------------------------- Part A
print("== Part A: native anchor ==")
gam, g5n = v61.gamma_matrices()
s1m = np.array([[0, 1], [1, 0]])
s3m = np.array([[1, 0], [0, -1]])
ok(np.array_equal(gam[0], np.kron(s1m, np.eye(2))) and np.array_equal(g5n, np.kron(s3m, np.eye(2))),
   "v61 basis: g0 = sigma1 (x) 1_2, g5 = sigma3 (x) 1_2 exactly")
ok(np.array_equal(g5n @ gam[0], np.kron(s3m @ s1m, np.eye(2))),
   "P-tie insertion g5 g0 = (sigma3 sigma1) (x) 1_2: the P-tied p = 0 ring is (2x2 ring) (x) 1_2, two identical copies")
SITES, DIRS = v61.SITES, v61.DIRECTIONS
ns, nd = len(SITES), len(DIRS)
ok((ns, nd, v61.NT) == (48, 11, 6), "archived lattice: 48 sites, 11 directions, 6 antiperiodic time slices")
Dw = v61.wilson_operator_from_links(np.ones((ns, nd), complex)) - float(M_V61) * np.eye(4 * ns)
V = np.zeros((4 * ns, 24))
for x, site in enumerate(SITES):
    for j in range(4):
        V[4 * x + j, 4 * site[0] + j] = 1 / np.sqrt(8)
T6n = np.zeros((L, L))
for t in range(L):
    T6n[t, (t + 1) % L] = -1 if t == L - 1 else 1
Pm4, Pp4 = (np.eye(4) - gam[0]) / 2, (np.eye(4) + gam[0]) / 2
ring0 = np.kron(np.eye(L), float(A0) * np.eye(4)) - np.kron(T6n, Pm4) - np.kron(T6n.T, Pp4)
ok(np.abs(V.T @ Dw @ V - ring0).max() < 1e-12 and np.abs(Dw @ V - V @ (V.T @ Dw @ V)).max() < 1e-12,
   "v61 D_W - M at flat links leaves p = 0 invariant and equals a0 - P- T6 - P+ T6^-1 there (a0 = 1 - M, r_t = 1)")

# ----------------------------------------------------------------------------- polynomial ring and Grassmann tools
CTX = fmpq_mpoly_ctx.get(("a", "e", "b"), "lex")        # a = m - 3 r_s, e = e0 (P-tie on-site), b = r_t
pa, pe, pb = CTX.gens()
P0 = pa * 0
P1 = P0 + 1
HALF = fmpq(1, 2)


def sgn(m1, m2):
    """sign of mono(m1) * mono(m2) = sign * mono(m1 | m2) for disjoint canonical (increasing-index) monomials."""
    inv = 0
    m = m2
    while m:
        low = m & -m
        inv += (m1 >> low.bit_length()).bit_count()
        m ^= low
    return -1 if inv & 1 else 1


def perm_sign(seq):
    inv = 0
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            if seq[i] > seq[j]:
                inv += 1
    return -1 if inv & 1 else 1


def bits(m):
    out = []
    while m:
        low = m & -m
        out.append(low.bit_length() - 1)
        m ^= low
    return out


def times_one_minus(E, coef, i, j):
    """E * (1 - coef g_i g_j) for an even nilpotent pair term; exp(-sum tau) = prod (1 - tau) for commuting even tau."""
    pm = (1 << i) | (1 << j)
    ps = 1 if i < j else -1
    out = dict(E)
    for m, c in E.items():
        if m & pm:
            continue
        s = sgn(m, pm) * ps
        nm = m | pm
        v = out.get(nm, P0) - (c * coef if s > 0 else -(c * coef))
        if v == 0:
            out.pop(nm, None)
        else:
            out[nm] = v
    return out


# ----------------------------------------------------------------------------- Part B: the ring, the basis change, theta
print("== Part B: S = S+ + theta(S+) + C, symbolically ==")
G0 = [[0, 1], [1, 0]]
G5 = [[1, 0], [0, -1]]
OM_P = [[sum(G5[i][k] * G0[k][j] for k in range(2)) for j in range(2)] for i in range(2)]   # g5 g0
Pm = [[Fr(1, 2), Fr(-1, 2)], [Fr(-1, 2), Fr(1, 2)]]
Pp = [[Fr(1, 2), Fr(1, 2)], [Fr(1, 2), Fr(1, 2)]]


def q(x):
    x = Fr(x)
    return fmpq(x.numerator, x.denominator)


def ring_poly(Om):
    """12 x 12 ring (index 2 t + i, as in P1.3e) with entries in Q[a, e, b]: A (x) 1 - b P- T6 - b P+ T6^-1."""
    X = [[P0 for _ in range(12)] for _ in range(12)]
    for t in range(L):
        for i in range(2):
            for j in range(2):
                X[2 * t + i][2 * t + j] += pa * (1 if i == j else 0) + pe * Om[i][j]
        tf, sf = (t + 1) % L, (-1 if t == L - 1 else 1)
        tb, sb = (t - 1) % L, (-1 if t == 0 else 1)
        for i in range(2):
            for j in range(2):
                X[2 * t + i][2 * tf + j] += -sf * pb * q(Pm[i][j])
                X[2 * t + i][2 * tb + j] += -sb * pb * q(Pp[i][j])
    return X


# new generators: u = psi0 + psi1, d = psi0 - psi1, ubar = psibar0 + psibar1, dbar = psibar0 - psibar1
#   psi = P' psi',  psibar = psibar' Q',  P' = Q' = [[1/2, 1/2], [1/2, -1/2]],  so psibar X psi = psibar' (Q' X P') psi'
PQ = [[Fr(1, 2), Fr(1, 2)], [Fr(1, 2), Fr(-1, 2)]]


def transform(X):
    Y = [[P0 for _ in range(12)] for _ in range(12)]
    for t in range(L):
        for s in range(L):
            for c in range(2):
                for d in range(2):
                    v = P0
                    for i in range(2):
                        for j in range(2):
                            if PQ[c][i] and PQ[j][d]:
                                v += q(PQ[c][i] * PQ[j][d]) * X[2 * t + i][2 * s + j]
                    Y[2 * t + c][2 * s + d] = v
    return Y


XP = transform(ring_poly(OM_P))
expect = {}
for t in range(L):
    expect[(2 * t, 2 * t)] = pa * HALF
    expect[(2 * t, 2 * t + 1)] = -pe * HALF
    expect[(2 * t + 1, 2 * t)] = pe * HALF
    expect[(2 * t + 1, 2 * t + 1)] = pa * HALF
    tf, sf = (t + 1) % L, (-1 if t == L - 1 else 1)
    tb, sb = (t - 1) % L, (-1 if t == 0 else 1)
    expect[(2 * t + 1, 2 * tf + 1)] = -sf * pb * HALF          # dbar(t) d(t+1): only g0 = -1 hops forward
    expect[(2 * t, 2 * tb)] = -sb * pb * HALF                  # ubar(t) u(t-1): only g0 = +1 hops backward
ok(all(XP[i][j] == expect.get((i, j), P0) for i in range(12) for j in range(12)),
   "g0 eigenbasis: X'' = Q'XP' has on-site [[a,-e0],[e0,a]]/2, forward hop -r_t/2 on d only, backward -r_t/2 on u only "
   "(antiperiodic signs at the 5|0 link)")

# generator layout (one copy): POSITIVE slices 1,2,3 -> slots 0,1,2; NEGATIVE slices 0,5,4 -> slots 0,1,2 (theta images)
# types k: 0 = u, 1 = d, 2 = ubar, 3 = dbar;  index = 4 slot + k (+ 12 if negative)
POS = {1: 0, 2: 1, 3: 2}
NEG = {0: 0, 5: 1, 4: 2}


def gidx(t, k):
    return 4 * POS[t] + k if t in POS else 12 + 4 * NEG[t] + k


GEN_T = {}
for t in range(L):
    for k in range(4):
        GEN_T[gidx(t, k)] = (t, k)
ok(sorted(GEN_T) == list(range(24)), "24 generators per copy: 12 positive-half (slices 1,2,3), 12 negative-half (0,5,4)")


# theta on the new generators, DERIVED from the v61-basis definition by linearity (not typed in):
#   theta psi_c(t) = s psibar_{1-c}(t'),  theta psibar_c(t) = s psi_{1-c}(t'),  t' = 1 - t mod 6,  s = -1 iff 1 - t < 0
def theta_old(kind, c, t):
    tp, s = (1 - t) % L, (-1 if 1 - t < 0 else 1)
    return {(("pb" if kind == "p" else "p"), 1 - c, tp): s}


NEW_IN_OLD = {0: {("p", 0): 1, ("p", 1): 1}, 1: {("p", 0): 1, ("p", 1): -1},
              2: {("pb", 0): 1, ("pb", 1): 1}, 3: {("pb", 0): 1, ("pb", 1): -1}}
OLD_IN_NEW = {("p", 0): {0: Fr(1, 2), 1: Fr(1, 2)}, ("p", 1): {0: Fr(1, 2), 1: Fr(-1, 2)},
              ("pb", 0): {2: Fr(1, 2), 3: Fr(1, 2)}, ("pb", 1): {2: Fr(1, 2), 3: Fr(-1, 2)}}
THETA = {}
for g, (t, k) in GEN_T.items():
    acc = {}
    for (kind, c), coef in NEW_IN_OLD[k].items():
        for (kind2, c2, t2), s in theta_old(kind, c, t).items():
            for k2, w in OLD_IN_NEW[(kind2, c2)].items():
                key = gidx(t2, k2)
                acc[key] = acc.get(key, 0) + coef * s * w          # real coefficients: antilinearity is trivial here
    acc = {key: v for key, v in acc.items() if v != 0}
    if not (len(acc) == 1 and abs(list(acc.values())[0]) == 1 and ((g < 12) != (list(acc)[0] < 12))):
        ok(False, f"theta image of generator {g} is not +-(one generator of the other half)")
    (img, val), = acc.items()
    THETA[g] = (int(val), img)
ok(len(THETA) == 24, "theta (derived from the v61-basis definition) maps each of the 24 new generators to +-(one generator "
                     "of the other half)")
ok(all(THETA[THETA[g][1]][1] == g and THETA[g][0] * THETA[THETA[g][1]][0] == 1 for g in range(24))
   and all(GEN_T[THETA[g][1]][1] == (GEN_T[g][1] + 2) % 4 for g in range(24)),
   "theta is an involution on generators; it maps u <-> ubar and d <-> dbar between the halves")


def theta_mono(m):
    """theta of the canonical monomial mono(m): antilinear, anti-multiplicative. Returns (coefficient +-1, mask)."""
    bs = bits(m)
    coef = 1
    seq = []
    for g in reversed(bs):
        s, img = THETA[g]
        coef *= s
        seq.append(img)
    coef *= perm_sign(seq)
    mask = 0
    for g in seq:
        mask |= 1 << g
    return coef, mask


def action_terms(XQ):
    """sum psibar'_c(t) XQ[(t,c),(s,d)] psi'_d(s) as a list of (coef, i, j): coef g_i g_j with g_i psibar-type."""
    terms = []
    for r in range(12):
        for col in range(12):
            v = XQ[r][col]
            if v != 0:
                t, c = divmod(r, 2)
                s, d = divmod(col, 2)
                terms.append((v, gidx(t, 2 + c), gidx(s, d)))
    return terms


def to_dict(terms):
    out = {}
    for coef, i, j in terms:
        pm = (1 << i) | (1 << j)
        s = 1 if i < j else -1
        v = out.get(pm, P0) + (coef if s > 0 else -coef)
        if v == 0:
            out.pop(pm, None)
        else:
            out[pm] = v
    return out


def theta_terms(terms):
    """theta of a quadratic element, as a dict mask -> coef (coefficients real: conj = id)."""
    out = {}
    for coef, i, j in terms:
        pm = (1 << i) | (1 << j)
        s0 = 1 if i < j else -1
        tc, tm = theta_mono(pm)
        v = out.get(tm, P0) + (coef if s0 * tc > 0 else -coef)
        if v == 0:
            out.pop(tm, None)
        else:
            out[tm] = v
    return out


FULLP, FULLN = (1 << 12) - 1, ((1 << 12) - 1) << 12


def split(terms):
    sp_, sm_, cr_ = [], [], []
    for coef, i, j in terms:
        m = (1 << i) | (1 << j)
        (sp_ if m & FULLN == 0 else sm_ if m & FULLP == 0 else cr_).append((coef, i, j))
    return sp_, sm_, cr_


TERMS = action_terms(XP)
SP, SM, CR = split(TERMS)
ok((len(TERMS), len(SP), len(SM), len(CR)) == (36, 16, 16, 4),
   "36 action terms per copy (24 on-site, 12 hops): 16 in S+, 16 in S-, 4 cross-plane (links 0|1 and 3|4)")
ok(theta_terms(SP) == to_dict(SM), "theta(S+) = S- identically in (a, e0, r_t): the P-tied action is theta-even off the cut")
BD = [gidx(1, 1), gidx(1, 2), gidx(3, 3), gidx(3, 0)]          # d(1), ubar(1), dbar(3), u(3)
ok(sorted({i for _, i, j in CR for i in (i, j) if i < 12}) == sorted(BD),
   "the cross-plane terms touch exactly four positive-half generators: d(1), ubar(1), dbar(3), u(3)")
minusC = {}
for coef, i, j in CR:
    pm = (1 << i) | (1 << j)
    s = 1 if i < j else -1
    minusC[pm] = minusC.get(pm, P0) - (coef if s > 0 else -coef)
target = {}
for beta in BD:
    s, img = THETA[beta]
    pm = (1 << beta) | (1 << img)
    target[pm] = target.get(pm, P0) + (pb * HALF) * (s * (1 if beta < img else -1))
ok(minusC == target, "-C = (r_t/2) sum_beta beta theta(beta) over the 4 boundary generators, identically (OS form, mu = r_t/2)")
XE = transform(ring_poly(G5))
SPe, SMe, _ = split(action_terms(XE))
ok(theta_terms(SPe) != to_dict(SMe), "teeth: for the eps-tie (Om = g5) theta(S+) != S- (its on-site e0 g5 is theta-odd, P1.3e (i))")

# ----------------------------------------------------------------------------- Part C: the full kernel, one copy
print("== Part C: one copy, every kernel entry, parametric ==")
t0 = time.time()
EP = {0: P1}
for coef, i, j in SP:
    EP = times_one_minus(EP, coef, i, j)
R = {0: P1}
for coef, i, j in SM + CR:
    R = times_one_minus(R, coef, i, j)
PSI_TYPE = sum(1 << g for g in range(24) if GEN_T[g][1] < 2)
ok(all((m & PSI_TYPE).bit_count() * 2 == m.bit_count() for m in list(EP) + list(R)),
   f"E+ = exp(-S+) ({len(EP)} non-zero coefficients) and R = exp(-S- - C) ({len(R)}) are fermion-number neutral "
   f"(every monomial has as many psi as psibar)")
kappa, kmask = theta_mono(FULLP)
ok(kmask == FULLN, f"theta(top+) = kappa top-, kappa = {kappa}")
KS = []
for r in range(5):
    for sub in itertools.combinations(BD, r):
        km = 0
        for g in sub:
            km |= 1 << g
        KS.append((r, km))
ok(len(KS) == 16, "16 boundary subsets K (Phi_K = ordered product of the boundary generators in K)")
MU = [(pb * HALF) ** r for r, _ in KS]


def W_entry(EPd, full, y, km):
    if y & km:
        return P0
    c = full ^ (y | km)
    v = EPd.get(c)
    if v is None:
        return P0
    s = sgn(y, km) * sgn(c, y | km)
    return v if s > 0 else -v


def M_entry(Rd, fulln, y, km, thetaf):
    tc, tm = thetaf(y)
    r = km | (fulln ^ tm)
    v = Rd.get(r)
    if v is None:
        return P0
    s = tc * sgn(r, tm)
    return v if s > 0 else -v


W = [[W_entry(EP, FULLP, y, km) for (_, km) in KS] for y in range(1 << 12)]
bad = 0
nonzero = 0
for y in range(1 << 12):
    for idx, (r, km) in enumerate(KS):
        lhs = M_entry(R, FULLN, y, km, theta_mono)
        rhs = W[y][idx] * MU[idx] * kappa
        if lhs != rhs:
            bad += 1
        elif lhs != 0:
            nonzero += 1
ok(bad == 0, f"all 16 x 4096 kernel entries: Top-[(R theta(Y'))_K] = kappa (r_t/2)^|K| Top+[E+ Y' Phi_K] as polynomials "
             f"in (a, e0, r_t) ({nonzero} non-zero), so Top[e^-S Y theta(Y')] = kappa sum_K (r_t/2)^|K| W[Y,K] W[Y',K]")
tri = True
for i, (ri, ki) in enumerate(KS):
    row = W[FULLP ^ ki]
    for j, (rj, kj) in enumerate(KS):
        v = row[j]
        if kj == ki:
            tri &= (v == 1 or v == -1)
        elif kj & ~ki:
            tri &= (v == 0)
ok(tri, "rows Y_K = (all positive generators except K): W[Y_K, K'] = 0 unless K' within K, and +-1 at K' = K, identically; "
        "so W has a unitriangular 16 x 16 minor and rank W = 16 for every (a, e0, r_t)")
Zpoly = sum((W[0][i] * W[0][i] * MU[i] for i in range(16)), P0) * kappa
Zfact = sum((W[0][i] * M_entry(R, FULLN, 0, KS[i][1], theta_mono) for i in range(16)), P0)
ok(Zpoly == Zfact and Zpoly != 0, "Z = Top[e^-S] = kappa sum_K (r_t/2)^|K| W[1,K]^2 (a non-zero polynomial)")
print(f"     Part C time {time.time() - t0:.1f} s")


# ----------------------------------------------------------------------------- Part D: independent Wick cross-check
print("== Part D: Wick (X^-1 determinants) vs the factorisation, every entry with deg <= 3 ==")


def ev(p, pt):
    return p(fmpq(pt[0].numerator, pt[0].denominator), fmpq(pt[1].numerator, pt[1].denominator),
             fmpq(pt[2].numerator, pt[2].denominator))


def fmat(XQ, pt):
    Mq = flint.fmpq_mat(12, 12)
    for i in range(12):
        for j in range(12):
            if XQ[i][j] != 0:
                Mq[i, j] = ev(XQ[i][j], pt)
    return Mq


def wick(seq, Ginv):
    """<g_1 ... g_n> for an ordered list of generators: det of <psi psibar> after reordering into psi psibar pairs."""
    ps = [p for p, g in enumerate(seq) if GEN_T[g][1] < 2]
    pbs = [p for p, g in enumerate(seq) if GEN_T[g][1] >= 2]
    if len(ps) != len(pbs):
        return fmpq(0)
    order = []
    for x, y in zip(ps, pbs):
        order += [x, y]
    sign = perm_sign(order)
    k = len(ps)
    if k == 0:
        return fmpq(sign)
    D = flint.fmpq_mat(k, k)
    for aa in range(k):
        t, kk = GEN_T[seq[ps[aa]]]
        col = 2 * t + kk
        for bb in range(k):
            t2, kk2 = GEN_T[seq[pbs[bb]]]
            row = 2 * t2 + (kk2 - 2)
            D[aa, bb] = Ginv[col, row]
    return D.det() * sign


LOW = [m for m in range(1 << 12) if m.bit_count() <= 3]
CENSUS = [(A0, Fr(1, 3), Fr(1)), (Fr(2), Fr(-1, 7), Fr(3, 2)), (Fr(-1, 2), Fr(3), Fr(1)), (A0, Fr(1, 2), Fr(-1))]
for pt in CENSUS:
    Xq = fmat(XP, pt)
    Ginv = Xq.inv()
    Wv = {y: [ev(W[y][i], pt) for i in range(16)] for y in LOW}
    Mv = {y: [ev(M_entry(R, FULLN, y, KS[i][1], theta_mono), pt) for i in range(16)] for y in LOW}
    Zv = ev(Zpoly, pt)
    detx = Xq.det()
    mism = 0
    cnt = 0
    for y in LOW:
        gy = bits(y)
        for y2 in LOW:
            tc, tm = theta_mono(y2)
            fac = sum((Wv[y][i] * Mv[y2][i] for i in range(16)), fmpq(0)) / Zv
            seq = gy + [THETA[g][1] for g in reversed(bits(y2))]
            sc = 1
            for g in bits(y2):
                sc *= THETA[g][0]
            wk = wick(seq, Ginv) * sc
            cnt += 1
            if fac != wk:
                mism += 1
    ok(mism == 0, f"(a, e0, r_t) = ({pt[0]}, {pt[1]}, {pt[2]}): all {cnt} entries <Y theta(Y')> with deg <= 3 agree "
                  f"(factorisation = Wick); Z / det X'' = {Zv / detx}")

# ----------------------------------------------------------------------------- Part E: consequences
print("== Part E: RP iff r_t >= 0; rank; negative vector; one-particle restriction; factor order ==")


def psd_charpoly(Mq):
    n = Mq.nrows()
    cp = Mq.charpoly().coeffs()            # ascending: c_0 + c_1 x + ... + x^n
    return all((c * (-1) ** (n - k)) >= 0 for k, c in enumerate(cp))


# (E1) structure: B = (kappa / Z) W diag((r_t/2)^|K|) W^T and kappa / Z = 1 / sum_K (r_t/2)^|K| W[1,K]^2.
ok(all(m == (pb * HALF) ** r for m, (r, _) in zip(MU, KS)) and kappa * kappa == 1,
   "kernel diagonal (r_t/2)^|K|: all entries >= 0 iff r_t >= 0; kappa / Z = 1 / sum_K (r_t/2)^|K| W[1,K]^2 > 0 for r_t >= 0")
# (E2) explicit failure at r_t < 0: the vector Y_K for |K| = 1 has W-row exactly +-e_K
negs = []
for pt in CENSUS:
    Zv = ev(Zpoly, pt)
    for i, (r, km) in enumerate(KS):
        y = FULLP ^ km
        val = sum((ev(W[y][j], pt) ** 2 * ev(MU[j], pt) for j in range(16)), fmpq(0)) * kappa / Zv
        if val < 0:
            negs.append((pt, r))
ok(all(pt[2] < 0 for pt, _ in negs) and any(pt[2] < 0 for pt, _ in negs),
   f"diagonal <Y_K theta(Y_K)> is negative exactly at the r_t < 0 census point (|K| = {sorted({r for _, r in negs})}): RP fails")
ok(all(all(W[FULLP ^ km][j] == 0 for j, (rj, kj) in enumerate(KS) if kj != km) for r, km in KS if r == 1)
   and all(all(W[FULLP ^ km][j] == 0 for j, (rj, kj) in enumerate(KS) if kj not in (km, 0)) for r, km in KS if r == 2),
   "identically in (a, e0, r_t): the W-row of Y_K is +-e_K for |K| = 1 and supported on {K, empty} for |K| = 2, so the "
   "unnormalised form is kappa r_t/2 on Y_K (|K| = 1) and kappa((r_t/2)^2 + W[Y_K, empty]^2) on Y_K (|K| = 2): for r_t < 0 "
   "these have opposite signs, so RP fails for every real (a, e0) whatever the sign of Z")
# exact sum-of-squares form of the fermion determinant: Z = det X'' identically (degree <= 12 per variable; 13^3 grid)
deg_ok = max(Zpoly.degrees()) <= 12
grid = range(-6, 7)
grid_bad = 0
for va in grid:
    for ve in grid:
        for vb in grid:
            pt3 = (Fr(va), Fr(ve), Fr(vb))
            if ev(Zpoly, pt3) != fmat(XP, pt3).det():
                grid_bad += 1
ok(deg_ok and grid_bad == 0,
   "Z = det X'' identically (both of degree <= 12 in each variable, equal on the 13^3 grid {-6..6}^3); hence "
   "det X = 4^6 det X'' = 4^6 sum_K (r_t/2)^|K| W[1,K]^2 >= 0 for all real a, e0 and r_t >= 0")
# (E3) one-particle restriction at the archived point (P1.3e's forms): rank 2, PSD; full B rank 16
pt = CENSUS[0]
Zv = ev(Zpoly, pt)
for name, gens in (("psi-linear", [gidx(t, k) for t in (1, 2, 3) for k in (0, 1)]),
                   ("psibar-linear", [gidx(t, k) for t in (1, 2, 3) for k in (2, 3)])):
    Bq = flint.fmpq_mat(6, 6)
    for i, g in enumerate(gens):
        for j, g2 in enumerate(gens):
            Bq[i, j] = sum((ev(W[1 << g][k], pt) * ev(MU[k], pt) * ev(W[1 << g2][k], pt) for k in range(16)), fmpq(0)) * kappa / Zv
    ok(Bq.transpose() == Bq and Bq.rank() == 2 and psd_charpoly(Bq),
       f"archived point: the {name} degree-1 block of B is symmetric PSD of rank 2 (P1.3e's one-particle form, recovered)")
Wq = flint.fmpq_mat(16, 16)
for i, (r, km) in enumerate(KS):
    for j in range(16):
        Wq[i, j] = ev(W[FULLP ^ km][j], pt)
ok(Wq.rank() == 16 and abs(Wq.det()) == 1, "archived point: the 16 x 16 minor has det +-1, so rank B = 16 = dim End(Fock(C^2))")
# (E4) the opposite factor order <theta(Y') Y> = (-1)^deg(Y) <Y theta(Y')> on non-zero entries: odd sector negative
g = gidx(1, 0)
tc, tm = theta_mono(1 << g)
Xq = fmat(XP, pt)
Ginv = Xq.inv()
fwd = wick([g, THETA[g][1]], Ginv) * THETA[g][0]
rev = wick([THETA[g][1], g], Ginv) * THETA[g][0]
ok(fwd > 0 and rev == -fwd, "factor order: <u(1) theta u(1)> > 0 and <theta u(1) u(1)> = -<u(1) theta u(1)> < 0 at the archived "
                           "point (P1.3e's calibration, now one entry of the full form)")

# ----------------------------------------------------------------------------- Part F: the p = 0 sector (two copies)
print("== Part F: the full p = 0 sector (two copies, 48 generators) ==")
t0 = time.time()


# doubled layout: positive copy 0 bits 0..11, positive copy 1 bits 12..23, negative copy 0 bits 24..35, copy 1 bits 36..47
def dbl(g, c):
    return 12 * c + g if g < 12 else 24 + 12 * c + (g - 12)


THETA2 = {}
for c in range(2):
    for g in range(24):
        s, img = THETA[g]
        THETA2[dbl(g, c)] = (s, dbl(img, c))


def theta_mono2(m):
    bs = bits(m)
    coef = 1
    seq = []
    for g in reversed(bs):
        s, img = THETA2[g]
        coef *= s
        seq.append(img)
    coef *= perm_sign(seq)
    mask = 0
    for g in seq:
        mask |= 1 << g
    return coef, mask


T2 = [(coef, dbl(i, c), dbl(j, c)) for c in range(2) for coef, i, j in TERMS]
FULLP2, FULLN2 = (1 << 24) - 1, ((1 << 24) - 1) << 24
SP2 = [x for x in T2 if ((1 << x[1]) | (1 << x[2])) & FULLN2 == 0]
SM2 = [x for x in T2 if ((1 << x[1]) | (1 << x[2])) & FULLP2 == 0]
CR2 = [x for x in T2 if x not in SP2 and x not in SM2]


def theta_terms2(terms):
    out = {}
    for coef, i, j in terms:
        pm = (1 << i) | (1 << j)
        s0 = 1 if i < j else -1
        tc, tm = theta_mono2(pm)
        v = out.get(tm, P0) + (coef if s0 * tc > 0 else -coef)
        if v == 0:
            out.pop(tm, None)
        else:
            out[tm] = v
    return out


def to_dict2(terms):
    out = {}
    for coef, i, j in terms:
        pm = (1 << i) | (1 << j)
        s = 1 if i < j else -1
        out[pm] = out.get(pm, P0) + (coef if s > 0 else -coef)
    return out


ok(len(SP2) == 32 and len(SM2) == 32 and len(CR2) == 8 and theta_terms2(SP2) == to_dict2(SM2),
   "two copies: theta(S+) = S- on the 48-generator p = 0 sector (32 + 32 terms), 8 cross-plane terms")
BD2 = [dbl(g, c) for c in range(2) for g in BD]
minusC2, target2 = {}, {}
for coef, i, j in CR2:
    pm = (1 << i) | (1 << j)
    minusC2[pm] = minusC2.get(pm, P0) - (coef if i < j else -coef)
for beta in BD2:
    s, img = THETA2[beta]
    pm = (1 << beta) | (1 << img)
    target2[pm] = target2.get(pm, P0) + (pb * HALF) * (s * (1 if beta < img else -1))
ok(minusC2 == target2, "two copies: -C = (r_t/2) sum over the 8 boundary generators of beta theta(beta)")
kappa2, km2 = theta_mono2(FULLP2)
ok(km2 == FULLN2, f"two copies: theta(top+) = kappa2 top-, kappa2 = {kappa2}")


def EP2(m):        # E+ of two copies = E+(copy 0) E+(copy 1); copy-0 positive bits precede copy-1's: no sign
    v0 = EP.get(m & 0xFFF)
    v1 = EP.get((m >> 12) & 0xFFF)
    return None if v0 is None or v1 is None else v0 * v1


def R2(m):         # R of two copies = R(copy 0) R(copy 1); interleaving sign = (-1)^{#neg0 * #pos1}
    r0 = (m & 0xFFF) | (((m >> 24) & 0xFFF) << 12)
    r1 = ((m >> 12) & 0xFFF) | (((m >> 36) & 0xFFF) << 12)
    v0, v1 = R.get(r0), R.get(r1)
    if v0 is None or v1 is None:
        return None
    s = -1 if (((m >> 24) & 0xFFF).bit_count() * ((m >> 12) & 0xFFF).bit_count()) & 1 else 1
    return v0 * v1 if s > 0 else -(v0 * v1)


KS2 = []
for r in range(9):
    for sub in itertools.combinations(BD2, r):
        km = 0
        for g in sub:
            km |= 1 << g
        KS2.append((r, km))
MU2 = {r: (pb * HALF) ** r for r in range(9)}


def W2(y, km):
    if y & km:
        return P0
    c = FULLP2 ^ (y | km)
    v = EP2(c)
    if v is None:
        return P0
    return v if sgn(y, km) * sgn(c, y | km) > 0 else -v


def M2(y, km):
    tc, tm = theta_mono2(y)
    r = km | (FULLN2 ^ tm)
    v = R2(r)
    if v is None:
        return P0
    return v if tc * sgn(r, tm) > 0 else -v


SAMPLE = []
for r in range(4):
    for sub in itertools.combinations(range(24), r):
        m = 0
        for g in sub:
            m |= 1 << g
        SAMPLE.append(m)
SAMPLE += [FULLP2 ^ m for m in list(SAMPLE)]
bad = nz = 0
for y in SAMPLE:
    for r, km in KS2:
        lhs = M2(y, km)
        rhs = W2(y, km) * MU2[r] * kappa2
        if lhs != rhs:
            bad += 1
        elif lhs != 0:
            nz += 1
ok(bad == 0, f"two copies: the kernel identity M[K,Y'] = kappa2 (r_t/2)^|K| W[Y',K] holds for all 256 K on every Y' of "
             f"degree <= 3 or >= 21 ({len(SAMPLE)} monomials, {nz} non-zero entries), as polynomials")
tri = True
for ri, ki in KS2:
    y = FULLP2 ^ ki
    for rj, kj in KS2:
        v = W2(y, kj)
        if kj == ki:
            tri &= (v == 1 or v == -1)
        elif kj & ~ki:
            tri &= (v == 0)
ok(tri, "two copies: W has a unitriangular 256 x 256 minor (rows Y_K), identically; rank 256 = dim End(Fock(C^4))")
print(f"     Part F time {time.time() - t0:.1f} s")

print()
print("PROVED (executed, exact): on the archived v61 p = 0 sector at flat links, after C13, the P-tied Grassmann measure")
print("(X = (a + e0 g5 g0) - r_t P- T6 - r_t P+ T6^-1) is reflection positive for the link reflection (planes 0|1, 3|4,")
print("g0 twist, antilinear anti-multiplicative, form <Y theta(Y')>) on the WHOLE positive-half algebra iff r_t >= 0, for")
print("every real a and e0: B = (kappa/Z) W diag((r_t/2)^|K|) W^T with rank W = 16 (one copy; 256 for the sector).")
print("One copy: every kernel entry executed. Two copies: hypotheses + derivation + the identity on 4650 x 256 entries.")
print("RP imposes no condition on e0 or a: W7's e0 stays free, and RP adds no scale (C12 still free).")
print(f"{N_OK} checks passed in {time.time() - T_START:.1f} s")
