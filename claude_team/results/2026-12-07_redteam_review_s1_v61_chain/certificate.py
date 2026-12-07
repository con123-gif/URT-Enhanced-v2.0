#!/usr/bin/env python3
"""Red-team review certificate for the s1 v61 chain (P1.2a, P1.2b, P1.3a, P1.3b, P1.3c).

Independent of the s1 certificates: none of them is imported or run. The only archived object used is the v61 Wilson
operator, imported unmodified from `Newton_Cathedral_Full_v61.py` (R_EXACT, M_EXACT, SITES, DIRECTIONS,
gamma_matrices, wilson_operator_from_links). Everything else is rebuilt here by a different method:

  A. P1.2a: the eight 𝒢₀ generators are re-built from scratch and checked on all 1056 half-terms of the archived
     operator (exact dyadic arithmetic, r kept as a separate coordinate); the signed-permutation group they induce
     is enumerated; the twisted-fixed site-diagonal matter space is reduced to Herm(4) by translation transitivity
     and solved exactly (sympy nullspace) for each of the four characters.
  B. P1.2b: link-level twisted-fixed spaces by an orbit / Schreier-generator computation in the real Clifford
     monomial basis {γ_A, iγ_A} (every map is a signed permutation, so ranks are exact integer ranks); the native
     K_s, W_s, K_t, W_t are transported along the orbits and shown to span the χ = 1 space.
  C. P1.3a/b/c at flat links: exact operator identities; det X(c) by exact rational determinants (python-flint)
     against the closed form; the 6-ring Hankel identity symbolically (sympy); the p = 0 ring blocks (A, B, C) by
     exact projection for every tie piece; det₄ = N²; the single-pole criterion N(B) = 0 against exact finite-ring
     propagators; Corollary 1's algebra symbolically.

Exits non-zero on any failure. Prints what it proved.
"""
from __future__ import annotations

import importlib.util
import itertools
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
import sympy as sp

T0 = time.time()
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
V61_PATH = ROOT / "research_archive/2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py"
spec = importlib.util.spec_from_file_location("v61_archive_redteam", V61_PATH)
v61 = importlib.util.module_from_spec(spec)
sys.modules["v61_archive_redteam"] = v61
spec.loader.exec_module(v61)

try:
    import flint  # python-flint
    HAVE_FLINT = True
except Exception:  # pragma: no cover
    HAVE_FLINT = False

CHECKS = 0


def ok(cond: bool, msg: str) -> None:
    global CHECKS
    if not cond:
        print(f"FAIL: {msg}")
        sys.exit(1)
    CHECKS += 1


def exact(x: complex) -> bool:
    """True if both parts of x are dyadic rationals representable exactly (sanity for exact float arithmetic)."""
    return all(abs(v * 2**20 - round(v * 2**20)) == 0 for v in (x.real, x.imag))


# ---------------------------------------------------------------------------------------------------------------
# Archived objects (imported, unmodified)
# ---------------------------------------------------------------------------------------------------------------
SITES = v61.SITES
SIDX = v61.SITE_INDEX
DIRS = v61.DIRECTIONS
NT, NS = v61.NT, v61.NS
R = v61.R_EXACT
M = v61.M_EXACT
GAM, G5 = v61.gamma_matrices()
I4 = np.eye(4, dtype=complex)
g0, g1, g2, g3 = GAM
NSITE = len(SITES)
ok(NSITE == 48 and len(DIRS) == 11, "48 sites and 11 link directions (3 spatial, 8 temporal)")


def shift(site, d):
    return tuple((site[i] + d[i]) % v61.LATTICE_SHAPE[i] for i in range(4))


def apsign(site, d):
    t = site[0] + d[0]
    return -1 if (t < 0 or t >= NT) else 1


# Half-terms in D-language. Each block is a pair (F0, F1) meaning F0 + r·F1 (r = R_EXACT kept symbolic).
# link l = (site i, direction k): forward half at (i, j) and backward half at (j, i), j = i + d_k.
LINKS = [(i, k) for i in range(NSITE) for k in range(len(DIRS))]
LIDX = {l: n for n, l in enumerate(LINKS)}


def fwd_block(k):
    if k < 3:
        return (GAM[k + 1] / 2, -I4 / 2)
    return ((g0 - I4) / 16, 0 * I4)


def bwd_block(k):
    if k < 3:
        return (-GAM[k + 1] / 2, -I4 / 2)
    return ((-g0 - I4) / 16, 0 * I4)


HALF = []  # (row site, col site, link index, orientation +1 fwd / -1 bwd, (F0, F1))
for n, (i, k) in enumerate(LINKS):
    j = SIDX[shift(SITES[i], DIRS[k])]
    s = apsign(SITES[i], DIRS[k])
    s2 = apsign(SITES[j], tuple(-v for v in DIRS[k]))
    ok(s == s2, "antiperiodic sign is a property of the link") if n < 1 else None
    f0, f1 = fwd_block(k)
    b0, b1 = bwd_block(k)
    HALF.append((i, j, n, +1, (s * f0, s * f1)))
    HALF.append((j, i, n, -1, (s * b0, s * b1)))
ok(all(h[0] != h[1] for h in HALF), "no link joins a site to itself (diagonal blocks are the mass term only)")
ok(len(HALF) == 1056, "1056 half-terms")

# provenance: the half-term list reproduces the archived builder exactly at random links
rng = np.random.default_rng(20261207)
for _ in range(2):
    th = rng.uniform(-np.pi, np.pi, size=(NSITE, len(DIRS)))
    U = np.exp(1j * th)
    Darch = v61.wilson_operator_from_links(U)
    D = np.zeros((192, 192), dtype=complex)
    rf = float(R)
    for x in range(NSITE):
        D[4 * x:4 * x + 4, 4 * x:4 * x + 4] = (3 * rf + 1) * I4
    for (a, b, n, o, (F0, F1)) in HALF:
        u = U[LINKS[n]] if o > 0 else np.conj(U[LINKS[n]])
        D[4 * a:4 * a + 4, 4 * b:4 * b + 4] += (F0 + rf * F1) * u
    ok(np.max(np.abs(D - Darch)) < 1e-13, "half-term model reproduces archived wilson_operator_from_links")
print(f"[A0] archived v61 operator imported and rebuilt as 1056 half-terms ({CHECKS} checks)")

# ---------------------------------------------------------------------------------------------------------------
# A. P1.2a — the generators of 𝒢₀ (and 𝒢₁), rebuilt from scratch
# ---------------------------------------------------------------------------------------------------------------


def site_map(fun):
    return [SIDX[fun(s)] for s in SITES]


def T_space(k):
    return lambda s: tuple((s[i] + (1 if i == k else 0)) % (NT if i == 0 else NS) for i in range(4))


GENS = {}
# (site permutation, unnormalised spinor factor S, norm n with S S† = n·1)
for k in (1, 2, 3):
    GENS[f"trans_e{k}"] = (site_map(T_space(k)), I4.copy(), 1)
GENS["trans_t"] = (site_map(T_space(0)), I4.copy(), 1)
GENS["quarter_12"] = (site_map(lambda s: (s[0], s[2], s[1], s[3])), I4 + g1 @ g2, 2)
GENS["quarter_23"] = (site_map(lambda s: (s[0], s[1], s[3], s[2])), I4 + g2 @ g3, 2)
GENS["inversion_P"] = (site_map(lambda s: (s[0], (-s[1]) % NS, (-s[2]) % NS, (-s[3]) % NS)), g0.copy(), 1)
GENS["time_reversal"] = (site_map(lambda s: ((-s[0]) % NT, s[1], s[2], s[3])), g1 @ g2 @ g3, 1)
G0_NAMES = list(GENS)
for k in (1, 2, 3):  # slice translations S₀(e_k): translate only the t = 0 slice
    GENS[f"slice0_e{k}"] = (site_map(lambda s, k=k: T_space(k)(s) if s[0] == 0 else s), I4.copy(), 1)
G1_NAMES = list(GENS)

for name, (perm, S, nrm) in GENS.items():
    ok(sorted(perm) == list(range(NSITE)), f"{name}: site map is a bijection")
    ok(np.allclose(S @ S.conj().T, nrm * I4, atol=0), f"{name}: S S† = n·1 exactly")


def Ad(S, nrm, F):
    return S @ F @ S.conj().T / nrm


def signed_perm(S, nrm):
    """The signed permutation of (γ0|γ1,γ2,γ3) induced by Ad_S; exact."""
    P = np.zeros((4, 4), dtype=int)
    for mu in range(4):
        img = Ad(S, nrm, GAM[mu])
        hits = []
        for nu in range(4):
            for sgn in (1, -1):
                if np.array_equal(img, sgn * GAM[nu]):
                    hits.append((nu, sgn))
        ok(len(hits) == 1, "Ad_S maps each γ_μ to ±γ_ν")
        P[hits[0][0], mu] = hits[0][1]
    return P


SP = {name: signed_perm(S, n) for name, (_, S, n) in GENS.items()}
CHAR = {}
for name, P in SP.items():
    ok(P[0, 0] != 0, f"{name}: keeps time and space apart")
    s0 = int(P[0, 0])
    detR = int(round(np.linalg.det(P[1:, 1:])))
    eps = int(round(np.linalg.det(P)))
    # ε is forced by the mass term: ρ(m γ5)ρ† = det(signed perm)·m γ5 must equal ε·m γ5
    _, S, n = GENS[name]
    ok(np.array_equal(Ad(S, n, G5), eps * G5), f"{name}: S γ5 S† = det(σ) γ5, so ε = det σ = s0·det R")
    ok(eps == s0 * detR, f"{name}: ε = s0·det R")
    CHAR[name] = {"1": 1, "detR": detR, "s0": s0, "eps": eps}

ok(CHAR["inversion_P"]["eps"] == -1 and CHAR["time_reversal"]["eps"] == -1, "inversion and time reversal have ε = −1")
ok(all(CHAR[n]["eps"] == 1 for n in G0_NAMES if n not in ("inversion_P", "time_reversal")), "the other generators have ε = +1")

# half-term matching: every half-term maps to (unit phase) × a half-term at the image site pair (D-language),
# both halves of a link go to the two halves of one link with conjugate phases, bijectively.
BYPAIR = {}
for h in HALF:
    BYPAIR.setdefault((h[0], h[1]), []).append(h)

LINKMAP = {}  # name -> list over links: (image link, case 'A' (orientation kept) / 'B' (reversed), phase c)
for name, (perm, S, nrm) in GENS.items():
    images = []
    phase_of = {}
    for (a, b, n, o, (F0, F1)) in HALF:
        A0, A1 = Ad(S, nrm, F0), Ad(S, nrm, F1)
        found = []
        for (a2, b2, n2, o2, (G0_, G1_)) in BYPAIR[(perm[a], perm[b])]:
            for c in (1, -1, 1j, -1j):
                if np.array_equal(A0, c * G0_) and np.array_equal(A1, c * G1_):
                    found.append((n2, o2, c))
        ok(len(found) == 1, f"{name}: half-term ({a},{b}) has exactly one unit-phase image")
        n2, o2, c = found[0]
        phase_of[(n, o)] = (n2, o * o2, c)
        images.append((n2, o2))
    ok(len(set(images)) == 1056, f"{name}: bijective on the 1056 half-terms")
    lm = []
    for n in range(len(LINKS)):
        nf, sf, cf = phase_of[(n, +1)]
        nb, sb, cb = phase_of[(n, -1)]
        ok(nf == nb and sf == sb and cb == np.conj(cf), f"{name}: both halves of a link go to one link, conjugate phases")
        lm.append((nf, "A" if sf == 1 else "B", cf))
    LINKMAP[name] = lm
    # and the operator really is covariant: ρ D(θ) ρ† = D(θ′) at random θ (float, the archived builder)
    th = rng.uniform(-np.pi, np.pi, size=len(LINKS))
    thp = np.zeros(len(LINKS))
    for n, (n2, case, c) in enumerate(lm):
        thp[n2] = (th[n] + np.angle(c)) if case == "A" else (-th[n] - np.angle(c))
    Dt = v61.wilson_operator_from_links(np.exp(1j * th).reshape(NSITE, len(DIRS)))
    Dtp = v61.wilson_operator_from_links(np.exp(1j * thp).reshape(NSITE, len(DIRS)))
    rho = np.zeros((192, 192), dtype=complex)
    for x in range(NSITE):
        rho[4 * perm[x]:4 * perm[x] + 4, 4 * x:4 * x + 4] = S / np.sqrt(nrm)
    ok(np.max(np.abs(rho @ Dt @ rho.conj().T - Dtp)) < 1e-12, f"{name}: ρ D(θ) ρ† = D(θ′) on the archived builder")
    h_t = np.kron(np.eye(NSITE), G5) @ (Dt - float(M) * np.eye(192))
    h_tp = np.kron(np.eye(NSITE), G5) @ (Dtp - float(M) * np.eye(192))
    eps = CHAR[name]["eps"]
    ok(np.max(np.abs(rho @ h_t @ rho.conj().T - eps * h_tp)) < 1e-12, f"{name}: ρ h(θ) ρ† = ε h(θ′)")

# the induced signed-permutation group
grp = {tuple(np.eye(4, dtype=int).flatten())}
frontier = list(grp)
gens_sp = [SP[n] for n in G0_NAMES]
while frontier:
    new = []
    for e in frontier:
        E = np.array(e).reshape(4, 4)
        for G in gens_sp:
            k = tuple((G @ E).flatten())
            if k not in grp:
                grp.add(k)
                new.append(k)
    frontier = new
ok(len(grp) == 96, "𝒢₀ spinor factors induce exactly 96 signed permutations")
ok(all(np.array(e).reshape(4, 4)[0, 0] != 0 for e in grp), "… all keeping time and space apart (B₃ × ℤ₂)")

# transitivity of translations on sites
orb = {0}
fr = [0]
while fr:
    nx = []
    for x in fr:
        for nme in ("trans_e1", "trans_e2", "trans_e3", "trans_t"):
            y = GENS[nme][0][x]
            if y not in orb:
                orb.add(y)
                nx.append(y)
    fr = nx
ok(len(orb) == 48, "the four translations are transitive on the 48 sites")
print(f"[A1] 𝒢₀ (8 generators) and 3 slice translations: exact covariances of the archived family; "
      f"96 signed permutations; translations transitive ({CHECKS} checks)")

# twisted-fixed site-diagonal matter. Translations have S = 1, ε = +1 and every χ = +1, so (transitivity) a fixed
# D is site-uniform: D = 1 ⊗ Γ_h. Solve Γ_h = εχ S Γ_h S†/n on Herm(4) exactly.
gs = [sp.Matrix(4, 4, lambda i, j: sp.nsimplify(complex(GAM[m][i, j]).real) + sp.I * sp.nsimplify(complex(GAM[m][i, j]).imag)) for m in range(4)]
g5s = sp.Matrix(4, 4, lambda i, j: sp.nsimplify(G5[i, j].real))


def to_sym(Mx):
    return sp.Matrix(4, 4, lambda i, j: sp.Rational(Fraction(Mx[i, j].real)) + sp.I * sp.Rational(Fraction(Mx[i, j].imag)))


herm_basis = []
for i in range(4):
    for j in range(4):
        E = sp.zeros(4, 4)
        if i == j:
            E[i, i] = 1
            herm_basis.append(E)
        elif i < j:
            E[i, j] = 1
            E[j, i] = 1
            herm_basis.append(E)
            F = sp.zeros(4, 4)
            F[i, j] = sp.I
            F[j, i] = -sp.I
            herm_basis.append(F)
ok(len(herm_basis) == 16, "Herm(4) basis")


def herm_coords(Mx):
    v = []
    for i in range(4):
        for j in range(4):
            if i == j:
                v.append(sp.re(Mx[i, i]))
            elif i < j:
                v.append(sp.re(Mx[i, j]))
                v.append(sp.im(Mx[i, j]))
    return sp.Matrix(v)


TABLE_SITE = {"1": g5s, "detR": gs[0], "s0": sp.I * g5s * gs[0], "eps": sp.eye(4)}
for chi in ("1", "detR", "s0", "eps"):
    rows = []
    for name in G0_NAMES:
        _, S, nrm = GENS[name]
        Ss = to_sym(S)
        fac = CHAR[name]["eps"] * CHAR[name][chi]
        cols = [herm_coords(sp.expand(fac * Ss * E * Ss.H / nrm)) - herm_coords(E) for E in herm_basis]
        rows.append(sp.Matrix.hstack(*cols))
    Mtx = sp.Matrix.vstack(*rows)
    ns = Mtx.nullspace()
    ok(len(ns) == 1, f"χ = {chi}: twisted-fixed site-diagonal matter is one-dimensional (site-uniform)")
    v = ns[0]
    Gam = sum((v[k] * herm_basis[k] for k in range(16)), sp.zeros(4, 4))
    T_ = TABLE_SITE[chi]
    ratio = None
    for i in range(4):
        for j in range(4):
            if T_[i, j] != 0:
                ratio = sp.simplify(Gam[i, j] / T_[i, j])
                break
        if ratio is not None:
            break
    ok(ratio is not None and sp.simplify(Gam - ratio * T_) == sp.zeros(4, 4), f"χ = {chi}: survivor is the table entry")
print(f"[A2] P1.2a table re-derived: χ=1 → 1⊗γ5, det R → 1⊗γ0, s0 → 1⊗iγ5γ0, ε → 1⊗1, each 1-dim ({CHECKS} checks)")
# (iii) for χ ∈ {1, ε}: the survivors γ5 and 1 are fixed by every element of 𝒢 because diagonal blocks of h(θ) are
# m·γ5 for every θ (no self-links, checked above) and ρ maps site fibres onto site fibres.
m_onsite = 3 * R + 1 - M
ok(m_onsite == Fraction(1275583512663433, 10**15), "m = 3R + 1 − M = 1275583512663433/10^15 ≠ 0")
print(f"[A3] P1.2a (iii): χ ∈ {{1, ε}} survivors are fixed by the full 𝒢 (diagonal of h is m·γ5, m ≠ 0) ({CHECKS} checks)")

# ---------------------------------------------------------------------------------------------------------------
# B. P1.2b — link-dressed deformations, orbit / Schreier computation in the Clifford monomial basis
# ---------------------------------------------------------------------------------------------------------------
MONO = []
for bits in itertools.product((0, 1), repeat=4):
    Mx = I4.copy()
    for mu, b in enumerate(bits):
        if b:
            Mx = Mx @ GAM[mu]
    MONO.append(Mx)
REAL_BASIS = MONO + [1j * Mx for Mx in MONO]  # 32 real basis vectors of M4(C)


def coords(Mx):
    v = np.zeros(32)
    for a, Bm in enumerate(MONO):
        z = np.trace(Bm.conj().T @ Mx) / 4
        v[a] = z.real
        v[16 + a] = z.imag
    return v


def as_matrix(fun):
    cols = []
    for Bm in REAL_BASIS:
        v = coords(fun(Bm))
        ok(np.array_equal(v, np.round(v)), "action is integral in the monomial basis")
        cols.append(np.round(v).astype(int))
    A = np.array(cols).T
    ok(all(np.count_nonzero(A[:, j]) == 1 for j in range(32)), "action is a signed permutation")
    return A


ACT = {}  # (name, case, c, chi) -> 32x32 signed permutation
def act(name, case, c, chi_val):
    key = (name, case, c, chi_val)
    if key not in ACT:
        _, S, nrm = GENS[name]
        if case == "A":
            f = lambda G: chi_val * np.conj(c) * Ad(S, nrm, G)
        else:
            f = lambda G: chi_val * c * G5 @ Ad(S, nrm, G.conj().T) @ G5
        ACT[key] = as_matrix(f)
    return ACT[key]


def fixed_space(names, chi):
    """Return (orbits, per-orbit nullspace dims, transports T_l, nullspace bases at reps)."""
    seen = {}
    orbits = []
    result = []
    for l0 in range(len(LINKS)):
        if l0 in seen:
            continue
        T = {l0: np.eye(32, dtype=int)}
        seen[l0] = len(orbits)
        cons = set()
        fr = [l0]
        while fr:
            nx = []
            for l in fr:
                for name in names:
                    l2, case, c = LINKMAP[name][l]
                    A = act(name, case, c, CHAR[name][chi])
                    img = A @ T[l]
                    if l2 not in T:
                        T[l2] = img
                        seen[l2] = len(orbits)
                        nx.append(l2)
                    else:
                        D = img - T[l2]
                        for row in D:
                            if row.any():
                                cons.add(tuple(int(x) for x in row))
            fr = nx
        orbits.append(sorted(T))
        if cons:
            C = sp.Matrix(sorted(cons))
            ns = C.nullspace()
        else:
            ns = [sp.Matrix(np.eye(32, dtype=int)[:, k]) for k in range(32)]
        result.append((l0, T, ns))
    return orbits, result


def native_vec(l, piece):
    i, k = LINKS[l]
    s = apsign(SITES[i], DIRS[k])
    if piece == "K":
        F = GAM[k + 1] / 2 if k < 3 else s * g0 / 16
    else:
        F = -I4 / 2 if k < 3 else -s * I4 / 16
    return coords(F)


# P1.2b tie table (D-language F; spatial Γ = F/2 on e_k, temporal Γ = s_l F/16)
TIE_F = {
    "1": ([lambda k: I4, lambda k: GAM[k]], [lambda k: I4, lambda k: g0]),
    "detR": ([lambda k: G5 @ g0, lambda k: G5 @ g0 @ GAM[k]], [lambda k: 1j * G5, lambda k: G5 @ g0]),
    "s0": ([lambda k: 1j * g0, lambda k: g0 @ GAM[k]], [lambda k: 1j * I4, lambda k: 1j * g0]),
    "eps": ([lambda k: G5, lambda k: 1j * G5 @ GAM[k]], [lambda k: G5, lambda k: 1j * G5 @ g0]),
}


def tie_vec(l, chi, which):
    i, k = LINKS[l]
    s = apsign(SITES[i], DIRS[k])
    if k < 3:
        return coords(TIE_F[chi][0][which](k + 1) / 2)
    return coords(s * TIE_F[chi][1][which](0) / 16)


for label, names, expect_sizes, expect_dim in (("𝒢₀", G0_NAMES, [144, 48, 144, 144, 48], 10), ("𝒢₁", G1_NAMES, [144, 384], 4)):
    for chi in ("1", "detR", "s0", "eps"):
        orbits, res = fixed_space(names, chi)
        sizes = sorted(len(o) for o in orbits)
        ok(sizes == sorted(expect_sizes), f"{label}: link orbits {sorted(expect_sizes)} (got {sizes})")
        dims = [len(ns) for (_, _, ns) in res]
        ok(all(d == 2 for d in dims) and sum(dims) == expect_dim, f"{label}, χ={chi}: 2 per orbit, total {expect_dim}")
        if label == "𝒢₁":
            # the table's two F's per orbit, transported, are fixed and span the space
            for (l0, T, ns) in res:
                B = np.array([[float(x) for x in v] for v in ns]).T  # 32 x 2
                for which in (0, 1):
                    v0 = tie_vec(l0, chi, which)
                    # v0 must lie in span(ns) and its transports must be the table vector on every link
                    sol, *_ = np.linalg.lstsq(B, v0, rcond=None)
                    ok(np.allclose(B @ sol, v0, atol=1e-12), f"𝒢₁ χ={chi}: table vector lies in the fixed space at rep")
                    for l, Tl in T.items():
                        ok(np.allclose(Tl @ v0, tie_vec(l, chi, which), atol=1e-12), f"𝒢₁ χ={chi}: table vector transported = table vector on link {l}")
                v_a, v_b = tie_vec(l0, chi, 0), tie_vec(l0, chi, 1)
                ok(np.linalg.matrix_rank(np.array([v_a, v_b])) == 2, "table vectors independent")
            if chi == "1":
                for (l0, T, ns) in res:
                    for piece in ("K", "W"):
                        v0 = native_vec(l0, piece)
                        for l, Tl in T.items():
                            ok(np.allclose(Tl @ v0, native_vec(l, piece), atol=1e-12), "native K/W transported = native K/W")
    print(f"[B] {label}: link orbits {sorted(expect_sizes)}; twisted-fixed dim {expect_dim} for each of the 4 ties ({CHECKS} checks)")

# native hop reproduction: K_s + R W_s + K_t + W_t = archived forward hops (by construction of fwd_block, checked
# against the archived builder in A0); the temporal U(1) holonomy derivative lies in the χ = s0 space only.
orbs1, res_s0 = fixed_space(G1_NAMES, "s0")
for chi in ("1", "detR", "s0", "eps"):
    orbits, res = fixed_space(G1_NAMES, chi)
    tmp = [r for r in res if LINKS[r[0]][1] >= 3][0]
    l0, T, ns = tmp
    i, k = LINKS[l0]
    s = apsign(SITES[i], DIRS[k])
    hol = coords(1j * s * (g0 - I4) / 16)  # ∂_φ of e^{iφ} s(γ0 − 1)/16
    B = np.array([[float(x) for x in v] for v in ns]).T
    sol, *_ = np.linalg.lstsq(B, hol, rcond=None)
    inside = np.allclose(B @ sol, hol, atol=1e-12)
    ok(inside == (chi == "s0"), f"temporal holonomy direction lies in the χ={chi} space iff χ = s0")
    sp_l = [r for r in res if LINKS[r[0]][1] < 3][0]
    l0s, Ts, nss = sp_l
    # spatial holonomy derivative at the orbit representative: i(γ_k − r)/2 with the exact rational r = R_EXACT.
    # If it is not in the fixed space at the representative, no fixed vector takes that value there.
    hs0 = coords(1j * GAM[LINKS[l0s][1] + 1] / 2)
    hs1 = coords(-1j * I4 / 2)
    hol_exact = sp.Matrix([sp.Rational(Fraction(a)) + sp.Rational(R.numerator, R.denominator) * sp.Rational(Fraction(b)) for a, b in zip(hs0, hs1)])
    Bex = sp.Matrix.hstack(*nss)
    ok(sp.Matrix.hstack(Bex, hol_exact).rank() == Bex.rank() + 1, f"uniform spatial phase direction is not in the χ={chi} space (exact)")
print(f"[B2] P1.2b Cor. 3: the uniform temporal phase direction i·s(γ0 − 1)/16 lies in the χ = s0 space only; "
      f"uniform spatial phases in none ({CHECKS} checks)")
# P1.2b (i): the slice translations are not in 𝒢₀ — they merge 𝒢₀ link orbits
orbs0, _ = fixed_space(G0_NAMES, "1")
orb_id = {l: n for n, o in enumerate(orbs0) for l in o}
for k in (1, 2, 3):
    lm = LINKMAP[f"slice0_e{k}"]
    ok(any(orb_id[l] != orb_id[lm[l][0]] for l in range(len(LINKS))), f"S₀(e{k}) moves a link to another 𝒢₀ orbit, so S₀(e{k}) ∉ 𝒢₀")

# ---------------------------------------------------------------------------------------------------------------
# C. P1.3a / P1.3b / P1.3c at flat links
# ---------------------------------------------------------------------------------------------------------------
SPATIAL = [l for l in range(len(LINKS)) if LINKS[l][1] < 3]
TEMPORAL = [l for l in range(len(LINKS)) if LINKS[l][1] >= 3]


def link_piece(gamma_of):
    """192x192 flat-link matrix of a link piece; gamma_of(l) is the forward D-block Γ_l, backward γ5 Γ† γ5."""
    X = np.zeros((192, 192), dtype=complex)
    for l in range(len(LINKS)):
        G = gamma_of(l)
        if G is None:
            continue
        i, k = LINKS[l]
        j = SIDX[shift(SITES[i], DIRS[k])]
        X[4 * i:4 * i + 4, 4 * j:4 * j + 4] += G
        X[4 * j:4 * j + 4, 4 * i:4 * i + 4] += G5 @ G.conj().T @ G5
    return X


def sgn(l):
    i, k = LINKS[l]
    return apsign(SITES[i], DIRS[k])


def kdir(l):
    return LINKS[l][1] + 1  # spatial gamma index for spatial links


PIECES = {
    "mass": np.kron(np.eye(NSITE), I4),
    "K_s": link_piece(lambda l: GAM[kdir(l)] / 2 if l in set(SPATIAL) else None),
    "W_s": link_piece(lambda l: -I4 / 2 if LINKS[l][1] < 3 else None),
    "K_t": link_piece(lambda l: sgn(l) * g0 / 16 if LINKS[l][1] >= 3 else None),
    "W_t": link_piece(lambda l: -sgn(l) * I4 / 16 if LINKS[l][1] >= 3 else None),
}
OMEGA = {"detR": G5 @ g0, "s0": 1j * g0, "eps": G5}
# P1.3c's table labels the temporal pieces (TA antisymmetric, TB symmetric). P1.2b lists the same two F's as a basis;
# for the ε row it lists them in the order (TB, TA). Both spans are what part B certified.
TATB = {"detR": (lambda k: 1j * G5, lambda k: G5 @ g0), "s0": (lambda k: 1j * I4, lambda k: 1j * g0),
        "eps": (lambda k: 1j * G5 @ g0, lambda k: G5)}
for chi in ("detR", "s0", "eps"):
    ok({tuple(np.round(f(0), 12).flatten()) for f in TATB[chi]} == {tuple(np.round(f(0), 12).flatten()) for f in TIE_F[chi][1]},
       f"P1.3c TA/TB pair = P1.2b temporal pair as a set ({chi})")
for chi in ("detR", "s0", "eps"):
    (si, sg) = TIE_F[chi][0]
    (ta, tb) = TATB[chi]
    PIECES[f"ON_{chi}"] = np.kron(np.eye(NSITE), OMEGA[chi])
    PIECES[f"SI_{chi}"] = link_piece(lambda l, si=si: si(kdir(l)) / 2 if LINKS[l][1] < 3 else None)
    PIECES[f"SG_{chi}"] = link_piece(lambda l, sg=sg: sg(kdir(l)) / 2 if LINKS[l][1] < 3 else None)
    PIECES[f"TA_{chi}"] = link_piece(lambda l, ta=ta: sgn(l) * ta(0) / 16 if LINKS[l][1] >= 3 else None)
    PIECES[f"TB_{chi}"] = link_piece(lambda l, tb=tb: sgn(l) * tb(0) / 16 if LINKS[l][1] >= 3 else None)
for nm, X in PIECES.items():
    ok(all(exact(z) for z in X.flatten()[np.flatnonzero(X)]), f"{nm}: dyadic entries (exact float arithmetic)")

# reference operators: spatial shifts S_k, antiperiodic time shift T (T[t,t+1] = 1, T[5,0] = −1), P0
def site_op(fun):
    O = np.zeros((NSITE, NSITE))
    for x, s in enumerate(SITES):
        y, c = fun(s)
        O[x, SIDX[y]] += c
    return O


Sk = [site_op(lambda s, k=k: (tuple((s[i] + (1 if i == k else 0)) % (NT if i == 0 else NS) for i in range(4)), 1)) for k in (1, 2, 3)]
Tm = site_op(lambda s: (((s[0] + 1) % NT, s[1], s[2], s[3]), -1 if s[0] == NT - 1 else 1))
Tinv = Tm.T
P0 = sum(np.linalg.matrix_power(Sk[0], a) @ np.linalg.matrix_power(Sk[1], b) @ np.linalg.matrix_power(Sk[2], c)
         for a in (0, 1) for b in (0, 1) for c in (0, 1)) / 8
ok(np.array_equal(np.linalg.matrix_power(Tm, 6), -np.eye(NSITE)), "T⁶ = −1 (antiperiodic)")
ok(np.array_equal(PIECES["K_s"], 0 * PIECES["K_s"]), "P1.3a (i): K_s(0) = 0 exactly")
ok(np.array_equal(PIECES["W_s"], -np.kron(sum(Sk), I4)), "P1.3a (i): W_s(0) = −Σ S_k ⊗ 1")
ok(np.array_equal(PIECES["K_t"], np.kron(P0 @ (Tm - Tinv) / 2, g0)), "P1.3a (i): K_t(0) = P0(T − T⁻¹)/2 ⊗ γ0")
ok(np.array_equal(PIECES["W_t"], -np.kron(P0 @ (Tm + Tinv) / 2, I4)), "P1.3a (i): W_t(0) = −P0(T + T⁻¹)/2 ⊗ 1")
CPI = {"detR": 1j, "s0": 1, "eps": 1j}
for chi in ("detR", "s0", "eps"):
    Om = OMEGA[chi]
    ok(np.array_equal(PIECES[f"SG_{chi}"], 0 * PIECES["mass"]), f"P1.3b/c (i): SG(0) = 0 ({chi})")
    ok(np.array_equal(PIECES[f"SI_{chi}"], np.kron(sum(Sk), Om)), f"P1.3c (i): SI(0) = Σ S_k ⊗ Ω ({chi})")
    ok(np.array_equal(PIECES[f"TA_{chi}"], np.kron(P0 @ (Tm - Tinv) / 2, CPI[chi] * Om @ g0)), f"P1.3c (i): TA(0) = P0(T−T⁻¹)/2 ⊗ cΩγ0 ({chi})")
    ok(np.array_equal(PIECES[f"TB_{chi}"], np.kron(P0 @ (Tm + Tinv) / 2, Om)), f"P1.3c (i): TB(0) = P0(T+T⁻¹)/2 ⊗ Ω ({chi})")
    ok(np.array_equal(Om @ g0, g0 @ Om) == (chi == "s0"), f"Ω commutes with γ0 iff T-tie ({chi})")
# P1.3b (ii): holonomy identity ∂φ K_t = TB_T, ∂φ W_t = −TA_T (shift every temporal phase by φ)
dKt = link_piece(lambda l: 1j * sgn(l) * g0 / 16 if LINKS[l][1] >= 3 else None)
dWt = link_piece(lambda l: -1j * sgn(l) * I4 / 16 if LINKS[l][1] >= 3 else None)
ok(np.array_equal(dKt, PIECES["TB_s0"]) and np.array_equal(dWt, -PIECES["TA_s0"]), "P1.3b (ii): ∂φK_t = TB, ∂φW_t = −TA")
print(f"[C1] flat-link operator identities of P1.3a (i), P1.3b (i)-(ii), P1.3c (i) exact ({CHECKS} checks)")

# C2. P1.3a (iii): det X(c) closed form, exact rational determinants
def Xc(m, ks, rs, kt, rt):
    return (m * PIECES["mass"] + ks * PIECES["K_s"] + rs * PIECES["W_s"] + kt * PIECES["K_t"] + rt * PIECES["W_t"])


def fmpq_det_of(pieces_coeffs):
    """Exact det over ℚ of Σ c·piece for real pieces (entries dyadic) and rational coefficients."""
    n = 192
    acc = [[Fraction(0)] * n for _ in range(n)]
    for c, Pm in pieces_coeffs:
        nz = np.argwhere(Pm != 0)
        for (i, j) in nz:
            z = Pm[i, j]
            ok(z.imag == 0, "real piece")
            acc[i][j] += c * Fraction(z.real)
    if HAVE_FLINT:
        Mq = flint.fmpq_mat(n, n, [flint.fmpq(v.numerator, v.denominator) for row in acc for v in row])
        d = Mq.det()
        return Fraction(int(d.p), int(d.q))
    return Fraction(sp.Matrix(acc).det())


def det_formula(m, ks, rs, kt, rt):
    a = m - 3 * rs
    mu = [a + 2 * j * rs for j in (1, 2, 3)]
    return mu[0] ** 72 * mu[1] ** 72 * mu[2] ** 24 * ((a * a + kt * kt / 4 + 3 * rt * rt / 4) ** 2 - 3 * a * a * rt * rt) ** 4 * (a * a + kt * kt) ** 4


pts = [(Fraction(7, 5), Fraction(3, 7), Fraction(2, 9), Fraction(5, 11), Fraction(4, 13)),
       (Fraction(-3, 4), Fraction(1, 3), Fraction(5, 8), Fraction(-2, 7), Fraction(9, 10))]
for (m_, ks, rs, kt, rt) in pts:
    d = fmpq_det_of([(m_, PIECES["mass"]), (ks, PIECES["K_s"]), (rs, PIECES["W_s"]), (kt, PIECES["K_t"]), (rt, PIECES["W_t"])])
    ok(d == det_formula(m_, ks, rs, kt, rt), f"P1.3a (iii): det X(c) closed form exact at {(m_, ks, rs, kt, rt)}")
print(f"[C2] P1.3a (iii): det X(c) = μ1^72 μ2^72 μ3^24 ((a²+κt²/4+3rt²/4)² − 3a²rt²)^4 (a²+κt²)^4, exact over ℚ "
      f"at 2 random rational points (flint={HAVE_FLINT}) ({CHECKS} checks)")

# C3. P1.3a (iii): closed-form spectrum (numerical eigvalsh vs closed form) and sea 96/96
m_, ks, rs, kt, rt = [float(v) for v in pts[0]]
h = np.kron(np.eye(NSITE), G5) @ Xc(m_, ks, rs, kt, rt)
ev = np.sort(np.linalg.eigvalsh((h + h.conj().T) / 2))
ok(np.max(np.abs(h - h.conj().T)) < 1e-15, "h(c) Hermitian")
a_ = m_ - 3 * rs
cf = []
for j in (0, 1, 2, 3):
    if j:
        mu = a_ + 2 * j * rs
        cf += [mu, -mu] * (12 * int(sp.binomial(3, j)))
for n in range(6):
    p0 = (2 * n + 1) * np.pi / 6
    E = np.sqrt((a_ - rt * np.cos(p0)) ** 2 + kt ** 2 * np.sin(p0) ** 2)
    cf += [E, -E, E, -E]
ok(len(cf) == 192 and np.max(np.abs(np.sort(cf) - ev)) < 1e-12, "P1.3a (iii): spectrum = ±μj (12·C(3,j)) ∪ ±E(p0) (2 each)")
ok(int(np.sum(ev < 0)) == 96, "sea 96/96 when invertible")
print(f"[C3] P1.3a (iii): closed-form spectrum matches eigvalsh to 1e-12; sea 96/96 ({CHECKS} checks)")

# C4. P1.3a (iv): Hankel identity on the 6-ring, symbolically
a_s, al, be = sp.symbols("a alpha beta")
Ts = sp.zeros(6, 6)
for t in range(6):
    Ts[t, (t + 1) % 6] = -1 if t == 5 else 1
Xs = a_s * sp.eye(6) - al * Ts - be * Ts.T
dX = sp.expand(Xs.det())
adj = Xs.adjugate()
gcol = [sp.expand(adj[t, 0]) for t in range(6)]
for t in (1, 2, 3):
    ok(sp.expand(gcol[t] * gcol[t + 2] - gcol[t + 1] ** 2 + al ** (4 - t) * be ** t * dX) == 0,
       f"P1.3a (iv): g(t)g(t+2) − g(t+1)² = −α^(4−t)β^t / det X (t = {t})")
# (T[t, t+1] = 1.) α = 0: g(t) = β^t a^(5−t)/(a⁶ + β⁶), t = 0..5 (P1.3b Cor. 2's form); β = 0: g(1..5) geometric, ratio a/α
for t in range(6):
    ok(sp.simplify(gcol[t].subs(al, 0) / dX.subs(al, 0) - be ** t * a_s ** (5 - t) / (a_s ** 6 + be ** 6)) == 0, f"α = 0: g({t}) closed form")
for t in range(1, 5):
    ok(sp.simplify(gcol[t + 1].subs(be, 0) / gcol[t].subs(be, 0) - a_s / al) == 0, f"β = 0: g({t + 1})/g({t}) = a/α")
D6 = (a_s ** 2 + (al - be) ** 2) * (a_s ** 4 - a_s ** 2 * (al ** 2 + 4 * al * be + be ** 2) + (al ** 2 + al * be + be ** 2) ** 2)
ok(sp.expand(dX - D6) == 0, "P1.3b (iv): det of the 6-ring a − αT − βT⁻¹ is D6(a, α, β) (symbolic)")
print(f"[C4] P1.3a (iv): Hankel identity proved symbolically; αβ = 0 gives one exponential; ring det = D6 ({CHECKS} checks)")

# C5. p = 0 ring blocks of every piece; A, C structure; 2B formula per tie (P1.3c (ii), P1.3b (iv))
Vt = np.kron(np.kron(np.eye(NT), np.ones((8, 1)) / np.sqrt(8)), I4)  # 192 x 24: p = 0 (spatially uniform) sector
# site order is (t, x1, x2, x3) lexicographic, so the 8 sites of slice t are contiguous
ok([s[0] for s in SITES] == [t for t in range(NT) for _ in range(8)], "site order: slices contiguous")
TAU = [I4, G5, 1j * G5 @ g0, g0]
for k in range(4):
    ok(np.array_equal(TAU[k] @ TAU[k], I4) and np.array_equal(TAU[k].conj().T, TAU[k]), "τ_k Hermitian involutions")
for a in range(1, 4):
    for b in range(a + 1, 4):
        ok(np.array_equal(TAU[a] @ TAU[b], -TAU[b] @ TAU[a]), "τ_a, τ_b anticommute")


def tau_coords(Mx):
    c = [np.trace(TAU[k] @ Mx) / 4 for k in range(4)]
    ok(np.allclose(sum(c[k] * TAU[k] for k in range(4)), Mx, atol=0), "block lies in 𝒜 = ⟨γ0, γ5⟩")
    return [sp.Rational(Fraction(z.real)) + sp.I * sp.Rational(Fraction(z.imag)) for z in c]


RING = {}
for nm, X in PIECES.items():
    Xp = Vt.conj().T @ X @ Vt
    ok(np.allclose((np.eye(192) - Vt @ Vt.conj().T) @ X @ Vt, 0, atol=1e-14), f"{nm}: p = 0 sector invariant")
    blk = lambda t, u: Xp[4 * t:4 * t + 4, 4 * u:4 * u + 4]
    A_ = blk(0, 0)
    B_ = -blk(0, 1)
    C_ = -blk(1, 0)
    for t in range(6):
        ok(np.allclose(blk(t, t), A_, atol=1e-14), f"{nm}: A t-independent")
        u = (t + 1) % 6
        sg_ = -1 if t == 5 else 1
        ok(np.allclose(blk(t, u), -sg_ * B_, atol=1e-14) and np.allclose(blk(u, t), -sg_ * C_, atol=1e-14), f"{nm}: ring form")
        for w in range(6):
            if w not in (t, u, (t - 1) % 6):
                ok(np.allclose(blk(t, w), 0, atol=1e-14), f"{nm}: range 1 in time")
    ok(np.allclose(C_, G5 @ B_.conj().T @ G5, atol=1e-14), f"{nm}: C = γ5 B† γ5")
    ok(np.allclose(A_, G5 @ A_.conj().T @ G5, atol=1e-14), f"{nm}: γ5 A† γ5 = A")
    A_, B_ = np.round(A_ * 2**12) / 2**12, np.round(B_ * 2**12) / 2**12
    RING[nm] = (tau_coords(A_), tau_coords(B_))

mS, ksS, rsS, ktS, rtS, eon, esi, esg, ea, es = sp.symbols("m kappa_s r_s kappa_t r_t e_on e_si e_sg e_a e_s", real=True)
COEF = {"mass": mS, "K_s": ksS, "W_s": rsS, "K_t": ktS, "W_t": rtS}


def assemble(chi):
    A = [0] * 4
    B = [0] * 4
    items = list(COEF.items())
    if chi != "1":
        items += [(f"ON_{chi}", eon), (f"SI_{chi}", esi), (f"SG_{chi}", esg), (f"TA_{chi}", ea), (f"TB_{chi}", es)]
    for nm, c in items:
        a_c, b_c = RING[nm]
        A = [A[k] + c * a_c[k] for k in range(4)]
        B = [B[k] + c * b_c[k] for k in range(4)]
    return [sp.expand(x) for x in A], [sp.expand(x) for x in B]


I_ = sp.I
CLAIM_2B = {
    "1": [rtS, 0, 0, -ktS],
    "detR": [rtS, -I_ * ea, I_ * es, -ktS],
    "s0": [rtS - I_ * ea, 0, 0, -ktS - I_ * es],
    "eps": [rtS, -es, -ea, -ktS],
}
Nf = lambda x: sp.expand(x[0] ** 2 - x[1] ** 2 - x[2] ** 2 - x[3] ** 2)
CLAIM_NB = {
    "1": (rtS ** 2 - ktS ** 2) / 4,
    "detR": (rtS ** 2 - ktS ** 2 + es ** 2 + ea ** 2) / 4,
    "eps": (rtS ** 2 - ktS ** 2 - es ** 2 - ea ** 2) / 4,
}
AB = {}
for chi in ("1", "detR", "s0", "eps"):
    A, B = assemble(chi)
    ok(all(sp.expand(2 * B[k] - CLAIM_2B[chi][k]) == 0 for k in range(4)), f"P1.3c (ii): 2B formula, tie {chi}")
    if chi in CLAIM_NB:
        ok(sp.expand(Nf(B) - CLAIM_NB[chi]) == 0, f"P1.3c (iii) table: N(B), tie {chi}")
    AB[chi] = (A, B)
# T-tie: N(B) = α′₊ · conj(β′₊) with P1.3b's α′₊ = (rt − κt − i(e_ta + e_tb))/2, β′₊ = (rt + κt + i(e_ta − e_tb))/2
alp = (rtS - ktS - I_ * (ea + es)) / 2
bep = (rtS + ktS + I_ * (ea - es)) / 2
ok(sp.expand(Nf(AB["s0"][1]) - alp * sp.conjugate(bep)) == 0, "P1.3c (iii) table: T-tie N(B) = α′₊·conj(β′₊)")
# A: untied A = a = m − 3 r_s; ties add e0·Ω with e0 = e_on + 3 e_si
a_sym = mS - 3 * rsS
ok(AB["1"][0] == [a_sym, 0, 0, 0], "untied A = (m − 3 r_s)·1")
e0 = eon + 3 * esi
ok(sp.expand(AB["s0"][0][0] - a_sym) == 0 and sp.expand(AB["s0"][0][3] - I_ * e0) == 0, "T-tie A = a + i e0 γ0 (P1.3b a′₊ = a + i e0)")
ok(AB["detR"][0][2] == sp.expand(-I_ * e0), "P-tie A = a − i e0 τ2 (Ω = γ5γ0)")
ok(AB["eps"][0][1] == sp.expand(e0), "ε-tie A = a + e0 γ5")
ok(all(sp.expand(AB[c][1][k].diff(esg)) == 0 and sp.expand(AB[c][0][k].diff(esg)) == 0 for c in ("detR", "s0", "eps") for k in range(4)) and
   all(sp.expand(AB[c][1][k].diff(ksS)) == 0 and sp.expand(AB[c][0][k].diff(ksS)) == 0 for c in AB for k in range(4)),
   "κ_s and e_sg never enter the p = 0 ring")
print(f"[C5] P1.3c (ii)-(iii): p = 0 ring A ⊗ 1 − B ⊗ T − C ⊗ T⁻¹ for all 20 pieces, 2B and N(B) per tie exact; "
      f"T-tie N(B) = α′₊ conj(β′₊) ({CHECKS} checks)")

# C6. det4 = N² on 𝒜 and the quartic P(z); criterion against exact finite-ring propagators
x0, x1, x2, x3 = sp.symbols("x0:4")
TAUs = [to_sym(Tk) for Tk in TAU]
s1m = sp.Matrix([[0, 1], [1, 0]]); s2m = sp.Matrix([[0, -sp.I], [sp.I, 0]]); s3m = sp.Matrix([[1, 0], [0, -1]])
kr = lambda A_, B_: sp.Matrix(sp.BlockMatrix([[A_[i, j] * B_ for j in range(A_.cols)] for i in range(A_.rows)]))
ok(TAUs[1] == kr(s3m, sp.eye(2)) and TAUs[2] == kr(-s2m, sp.eye(2)) and TAUs[3] == kr(s1m, sp.eye(2)),
   "(τ1, τ2, τ3) = (σ3, −σ2, σ1) ⊗ 1₂ in the v61 basis, so 𝒜 = M2(ℂ) ⊗ 1_spin")
Xg = x0 * TAUs[0] + x1 * TAUs[1] + x2 * TAUs[2] + x3 * TAUs[3]
ok(sp.expand(Xg.det() - (x0 ** 2 - x1 ** 2 - x2 ** 2 - x3 ** 2) ** 2) == 0, "det4 x = N(x)² on 𝒜")


def ring_matrix(A, B):
    """Exact 24x24 p = 0 ring from τ-coordinates (sympy)."""
    def blockM(c):
        return sum((c[k] * sp.Matrix(4, 4, lambda i, j: sp.nsimplify(TAU[k][i, j].real) + sp.I * sp.nsimplify(TAU[k][i, j].imag)) for k in range(4)), sp.zeros(4, 4))
    Am, Bm = blockM(A), blockM(B)
    Cm = sp.Matrix(G5.real.astype(int)) * Bm.H * sp.Matrix(G5.real.astype(int))
    Xr = sp.zeros(24, 24)
    for t in range(6):
        u = (t + 1) % 6
        s_ = -1 if t == 5 else 1
        Xr[4 * t:4 * t + 4, 4 * t:4 * t + 4] = Am
        Xr[4 * t:4 * t + 4, 4 * u:4 * u + 4] = -s_ * Bm
        Xr[4 * u:4 * u + 4, 4 * t:4 * t + 4] = -s_ * Cm
    return Xr


def _realify(re_, im_):
    n, k = len(re_), len(re_[0])
    top = [re_[i] + [-v for v in im_[i]] for i in range(n)]
    bot = [im_[i] + re_[i] for i in range(n)]
    return top + bot


def _fq(rows):
    return flint.fmpq_mat(len(rows), len(rows[0]), [flint.fmpq(v.numerator, v.denominator) for r in rows for v in r])


def n_exponentials(Xr):
    """Exact complex rank of the 3x3 block Hankel of g(1..5), g(t) = X⁻¹[t, 0] (4x4 blocks), via python-flint over ℚ
    on the realification (rank_ℝ = 2·rank_ℂ)."""
    re_ = [[Fraction(str(sp.re(Xr[i, j]))) for j in range(24)] for i in range(24)]
    im_ = [[Fraction(str(sp.im(Xr[i, j]))) for j in range(24)] for i in range(24)]
    Rm = _fq(_realify(re_, im_))
    rhs = [[Fraction(1 if (i == j) else 0) for j in range(4)] for i in range(24)] + [[Fraction(0)] * 4 for _ in range(24)]
    sol = Rm.solve(_fq(rhs))
    Gr = [[Fraction(int(sol[i, j].p), int(sol[i, j].q)) for j in range(4)] for i in range(24)]
    Gi = [[Fraction(int(sol[24 + i, j].p), int(sol[24 + i, j].q)) for j in range(4)] for i in range(24)]
    blk = lambda Mx, t: [Mx[4 * t + i] for i in range(4)]
    Hr, Hi = [], []
    for bi in range(3):
        for i in range(4):
            Hr.append(sum((blk(Gr, 1 + bi + bj)[i] for bj in range(3)), []))
            Hi.append(sum((blk(Gi, 1 + bi + bj)[i] for bj in range(3)), []))
    rk = _fq(_realify(Hr, Hi)).rank()
    ok(rk % 2 == 0, "realified rank is even")
    return rk // 2


Rq = sp.Rational
cases = [
    # (tie, values, expect N(B) == 0, expected exponential count in 4x4 blocks: one pair -> 4, two pairs -> 8)
    ("1", {mS: Rq(3, 2), rsS: Rq(1, 5), ktS: Rq(2, 3), rtS: Rq(2, 3)}, True),
    ("1", {mS: Rq(3, 2), rsS: Rq(1, 5), ktS: Rq(1, 3), rtS: Rq(2, 3)}, False),
    ("detR", {mS: Rq(3, 2), rsS: Rq(1, 5), ktS: 3, rtS: 1, ea: 2, es: 2, eon: Rq(1, 7), esi: Rq(1, 9)}, True),
    ("detR", {mS: Rq(3, 2), rsS: Rq(1, 5), ktS: 1, rtS: 1, ea: Rq(1, 2), es: 0, eon: Rq(1, 7), esi: Rq(1, 9)}, False),
    ("s0", {mS: Rq(3, 2), rsS: Rq(1, 5), ktS: Rq(4, 5), rtS: Rq(4, 5), ea: Rq(-1, 3), es: Rq(1, 3), eon: Rq(1, 7), esi: Rq(1, 9)}, True),
    ("s0", {mS: Rq(3, 2), rsS: Rq(1, 5), ktS: Rq(4, 5), rtS: Rq(4, 5), ea: Rq(1, 3), es: Rq(1, 3), eon: Rq(1, 7), esi: Rq(1, 9)}, False),
    ("eps", {mS: Rq(3, 2), rsS: Rq(1, 5), ktS: 3, rtS: 5, ea: 0, es: 4, eon: Rq(1, 7), esi: Rq(1, 9)}, True),
    ("eps", {mS: Rq(3, 2), rsS: Rq(1, 5), ktS: 1, rtS: 1, ea: Rq(1, 2), es: Rq(1, 3), eon: Rq(1, 7), esi: Rq(1, 9)}, False),
]
zz = sp.symbols("z")
for chi, vals, on_locus in cases:
    A, B = AB[chi]
    A = [sp.nsimplify(x.subs(vals)) for x in A]
    B = [sp.nsimplify(x.subs(vals)) for x in B]
    NB = sp.simplify(Nf(B))
    ok((NB == 0) == on_locus, f"tie {chi}: N(B) = 0 is {on_locus} at the test point")
    Xr = ring_matrix(A, B)
    nexp = n_exponentials(Xr)
    ok(nexp == (4 if on_locus else 8), f"tie {chi}: finite-ring block-Hankel rank {nexp} (one pair ⟺ N(B) = 0)")
    # roots in ℂ* of z⁴·det4(A − zB − C/z), computed directly (not via N)
    def blockM(c):
        return sum((c[k] * sp.Matrix(4, 4, lambda i, j: sp.nsimplify(TAU[k][i, j].real) + sp.I * sp.nsimplify(TAU[k][i, j].imag)) for k in range(4)), sp.zeros(4, 4))
    Am, Bm = blockM(A), blockM(B)
    Cm = sp.Matrix(G5.real.astype(int)) * Bm.H * sp.Matrix(G5.real.astype(int))
    poly = sp.Poly(sp.expand((zz * Am - zz ** 2 * Bm - Cm).det()), zz)
    coeffs = poly.all_coeffs()[::-1]
    low = next(k for k, c in enumerate(coeffs) if sp.simplify(c) != 0)
    n_roots = poly.degree() - low
    ok(n_roots == (4 if on_locus else 8), f"tie {chi}: z-roots in ℂ* of det4 = {n_roots}")
print(f"[C6] det4 = N² on 𝒜; at 8 exact test points (on/off N(B) = 0, all four ties, incl. the Cor. 4 points) the exact "
      f"finite-ring block-Hankel rank and the ℂ* root count agree with the N(B) criterion ({CHECKS} checks)")

# C7. Corollary 1 of P1.3c (and P1.3a Cor. 1, P1.3b Cor. 1): algebra of c2 and c4
lam = sp.symbols("lambda")
for chi in ("1", "detR", "s0", "eps"):
    B0 = [Rq(1, 2), 0, 0, Rq(-1, 2)]
    # δB from 2B formula minus archived (r_t = κ_t = 1 at y = 0): δr_t, δκ_t and the tied e's are degree-2 in y
    drt, dkt = sp.symbols("drt dkt", real=True)
    full = [sp.sympify(x).subs({rtS: 1 + lam ** 2 * drt, ktS: 1 + lam ** 2 * dkt, ea: lam ** 2 * ea, es: lam ** 2 * es}, simultaneous=True) / 2 for x in CLAIM_2B[chi]]
    Nl = sp.Poly(sp.expand(Nf(full)), lam)
    c = {d: sp.expand(Nl.coeff_monomial(lam ** d)) for d in (0, 2, 4)}
    ok(c[0] == 0, f"N(B0) = 0 ({chi})")
    exp_c2 = (drt - dkt) / 2 + (-I_ * (ea + es) / 2 if chi == "s0" else 0)
    ok(sp.expand(c[2] - exp_c2) == 0, f"c2 = (δrt − δκt)/2 (+ −i(e_a + e_s)/2 for T) ({chi})")
    c4_on = sp.expand(c[4].subs(dkt, drt).subs(ea, -es) if chi == "s0" else c[4].subs(dkt, drt))
    exp_c4 = {"1": 0, "detR": (ea ** 2 + es ** 2) / 4, "eps": -(ea ** 2 + es ** 2) / 4, "s0": 0}[chi]
    ok(sp.expand(c4_on - exp_c4) == 0, f"c4 after c2 = 0 is {exp_c4} ({chi}): definite for P/ε, identically 0 for T")
print(f"[C7] Cor. 1 algebra: c2 and c4 per tie exact; P- and ε-tie c4 = ±(e_s² + e_a²)/4 definite, T-tie c4 ≡ 0 on "
      f"e_a = −e_s ({CHECKS} checks)")
# C7b. P1.3c Cor. 2: after C13 on an open set, P(z) = N(zA − z²B − C) on the extracted ring blocks
for chi in ("detR", "eps", "s0"):
    A, B = AB[chi]
    sub = {ktS: rtS, ea: 0, es: 0} if chi != "s0" else {ktS: rtS, ea: -es}
    A = [sp.expand(x.subs(sub)) for x in A]
    B = [sp.expand(x.subs(sub)) for x in B]
    Cc = [sp.conjugate(B[0]), sp.conjugate(B[1]), -sp.conjugate(B[2]), -sp.conjugate(B[3])]  # C = γ5 B† γ5
    xz = [zz * A[k] - zz ** 2 * B[k] - Cc[k] for k in range(4)]
    Pz = sp.Poly(sp.expand(Nf(xz)), zz)
    ok(Pz.degree() == 3 and sp.expand(Pz.coeff_monomial(1)) == 0, f"Cor. 2 ({chi}): after C13, P(z) = z·(quadratic)")
    q2, q1, q0 = [sp.expand(Pz.coeff_monomial(zz ** k)) for k in (3, 2, 1)]
    if chi in ("detR", "eps"):
        sgn_ = 1 if chi == "detR" else -1
        # roots z, 1/z of q2 z² + q1 z + q0 with q2 = q0: z + 1/z = −q1/q2
        ok(sp.simplify(q2 - q0) == 0, f"Cor. 2 ({chi}): roots pair as z ↔ 1/z (real case)")
        ok(sp.simplify(-q1 / q2 - (a_sym ** 2 + rtS ** 2 + sgn_ * e0 ** 2) / (a_sym * rtS)) == 0,
           f"Cor. 2 ({chi}): z + 1/z = (a² + rt² {'+' if sgn_ > 0 else '−'} e0²)/(a rt)")
    else:
        ap = a_sym + I_ * e0
        bp = rtS - I_ * es  # β′₊ with e_tb = e_s
        ok(sp.simplify(q2 * (bp / ap) ** 2 + q1 * (bp / ap) + q0) == 0, "Cor. 2 (T): z0 = β′/a′ is a root (complex: holonomy phase)")
print(f"[C7b] P1.3c Cor. 2: after C13 the quartic is z·(quadratic); P: z+1/z = (a²+rt²+e0²)/(a rt), ε: (a²+rt²−e0²)/(a rt), "
      f"T: z0 = β′/a′ ({CHECKS} checks)")

# C8. P1.3a (v): the archived point
a0 = 1 - M
ok(a0 == Fraction(52264851973219, 250000000000000), "a0 = 1 − M exact")
rs0 = R
ok(a0 > 0 and a0 < 1 and all(a0 + 2 * j * rs0 > 0 for j in (1, 2, 3)), "c0 in the chamber 𝒞0 (rt = κt = 1 > a0 > 0, μj > 0)")
if HAVE_FLINT:
    E0 = -flint.arb(flint.fmpq(a0.numerator, a0.denominator)).log()
    ok(E0.overlaps(flint.arb("1.56513681911695", "5.4e-15")) or abs(float(E0.mid()) - 1.56513681911695) < 6e-15, "E0 = −ln(1 − M) ≈ 1.56513681911695")
    print(f"[C8] P1.3a (v): archived point in 𝒞0, E0 = −ln(1 − M) = {E0} ({CHECKS} checks)")
print(f"ALL PASS: {CHECKS} checks, {time.time() - T0:.1f} s")
