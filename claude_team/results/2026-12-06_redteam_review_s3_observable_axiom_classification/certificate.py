#!/usr/bin/env python3
"""Red-team review certificate for s3.observable_axiom_classification (P3.1).

Independent of the s3 certificate: nothing here imports or runs it, and nothing runs observable_map_search.py.
The method differs from the author's (who took the archived atoms as given and tested the axioms on them):
  A. provenance: the hidden P3+P5 source measure mu = sum_lambda tr(P_lambda G) delta_lambda of K = H + c*Abar is
     rebuilt from cathedral_engine native operators on the chi_4-isotypic 16-space, for all 768 proper-A5 classes
     (python-flint charpoly factorisation, CRT spectral idempotents). On each branch H and Abar are tested to act as
     scalars (h, a), so K_c = h + c*a there for every c: the orbit-1 family is obtained for all c at once;
  B. the six archived values and h_eff, from the rebuilt measure (Fractions);
  C. the axiom table (Theorem A): a holding cell by a symbolic identity on generic measures (sympy) or, for RGW, by
     the invariance of (m0, m_-1) under explicit Schur complements computed in an orthogonal, unnormalised basis
     (rational Gram forms, not the inverse-block identity) plus the symbolic 3x3 block identity; a failing cell by
     an exact rational counterexample;
  D. Theorem B by enumerating all 511 non-empty axiom subsets;
  E. Theorem C: the executable steps (rank-1 Schur reduction of the archived measure to m0*delta_{h_eff}; the
     RGW+P chain to a constant, explicitly; the RGc selection inside alpha*m0 + beta*chi; three CLi power means);
  F. the orbit-1 closed form h_eff(c), its monotonicity and h_eff(0).
Exits non-zero on any failed assertion.
"""
import itertools
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'cathedral_engine').is_dir())
sys.path.insert(0, str(ROOT))
from cathedral_engine import histories as hs  # noqa: E402

import flint  # noqa: E402
import sympy as sp  # noqa: E402

t0 = time.time()
FAILS, NOK = [], [0]


def check(cond, msg):
    if cond:
        NOK[0] += 1
        print('  ok  ', msg)
    else:
        FAILS.append(msg)
        print('  FAIL', msg)


def fq(x):
    return Fr(int(x.p), int(x.q))


# ============================================================ A. the hidden-source measure of K = H + c Abar, rebuilt
print('A. hidden P3+P5 source measure of K = H + c*Abar on the chi_4-isotypic 16-space (cathedral_engine operators)')
N = 64
classes = hs.a5_classes()
orbit = hs.q24_orbit_classes
O1 = frozenset(hs.selected_orbit()['classes'])
check(len(classes) == 768 and len(O1) == 8 and orbit(min(O1)) == O1,
      '768 proper-A5 classes; the engine-selected dictionary orbit (Q64 orbit 1) is one Q24 orbit of 8 classes')
perms = [np.array(p) for p in hs.a5_on_codes()]


def order(p):
    r, k = p.copy(), 1
    while not np.array_equal(r, np.arange(N)):
        r, k = p[r], k + 1
    return k


chi4 = {1: 4, 2: 0, 3: 1, 5: -1}
Rm = []
for p in perms:
    R = np.zeros((N, N), dtype=np.int64)
    R[np.arange(N), p] = 1
    Rm.append(R)
P4x15 = sum(chi4[order(p)] * R for p, R in zip(perms, Rm))
check(np.array_equal(P4x15 @ P4x15, 15 * P4x15) and np.trace(P4x15) == 15 * 16, '15 P_4 is the chi_4 isotypic idempotent, rank 16')
Hb = hs.hbits()


def fm(A, den=1):
    A = np.asarray(A)
    return flint.fmpq_mat(A.shape[0], A.shape[1], [flint.fmpq(int(v), den) for v in A.ravel()])


def fm_frac(A):
    return flint.fmpq_mat(len(A), len(A[0]), [flint.fmpq(v.numerator, v.denominator) for r in A for v in r])


Rr, rk = fm(P4x15).rref()
piv = []
for i in range(rk):
    for j in range(N):
        if Rr[i, j] != 0:
            piv.append(j)
            break
Bm = fm(P4x15[:, piv])
Bp = (Bm.transpose() * Bm).inv() * Bm.transpose()
cp = hs.carrier_projectors()
G3, G5 = fm_frac(cp['H3']), fm_frac(cp['H5'])
P4 = fm(P4x15, 15)
check(rk == 16 and P4 * G3 == G3 and P4 * G5 == G5,
      'the hidden source G = U_h(P3+P5)U_h^T lies in the chi_4 space, so only K on im P_4 is seen')
gsrc = Bp * (G3 + G5) * Bm
HV = Bp * fm(Hb) * Bm
check(fm(Hb) * Bm == Bm * HV, 'im P_4 is H-invariant')
I16 = flint.fmpq_mat(16, 16, [1 if i == j else 0 for i in range(16) for j in range(16)])


def abar240(D):
    idx = np.array(hs.dictionary_index(D))
    inv = np.empty(N, dtype=np.int64)
    inv[idx] = np.arange(N)
    X2 = hs.Q2()[np.ix_(inv, inv)]
    Y2 = 2 * np.eye(N, dtype=np.int64) - X2
    Y = Y2.T @ Y2                                     # 4A, A = (I - Q)^T (I - Q)
    return sum(Y[np.ix_(p, p)] for p in perms)        # 240 Abar (60-element Reynolds average)


def mat_poly(poly, A):
    out = flint.fmpq_mat(A.nrows(), A.ncols())
    for k in reversed(range(poly.degree() + 1)):
        out = out * A + I16 * poly[k]
    return out


def trace(A):
    return sum((A[i, i] for i in range(A.nrows())), flint.fmpq(0))


def branch_data(D, c):
    """Distinct eigenvalues of K_c = H + c Abar on im P_4: list of (degree, rank, root, weight, h, a).
    weight = tr(E G) (total over the factor); root, h, a are Fractions for a linear factor where H = h and
    Abar = a act as scalars on the eigenspace (then K_c' = h + c' a there for every c'), else None."""
    A = abar240(D)
    AV = Bp * fm(A, 240) * Bm
    assert fm(A, 240) * Bm == Bm * AV, 'im P_4 is Abar-invariant'
    cq = flint.fmpq(c.numerator, c.denominator)
    KV = HV + AV * cq
    _, fac = KV.charpoly().factor()
    fs = [f for f, _ in fac]
    prod = I16
    for f in fs:
        prod = prod * mat_poly(f, KV)
    assert prod == flint.fmpq_mat(16, 16), 'K diagonalisable on im P_4'
    out, Esum = [], flint.fmpq_mat(16, 16)
    for i, f in enumerate(fs):
        F = flint.fmpq_poly([1])
        for j, g in enumerate(fs):
            if j != i:
                F = F * g
        g_, s_, _ = F.xgcd(f)
        E = mat_poly(s_ * F / g_, KV)
        assert E * E == E
        Esum = Esum + E
        rank = int(trace(E))
        w = fq(trace(E * gsrc))
        root = h = a = None
        if f.degree() == 1:
            root = fq(-f[0] / f[1])
            hq = trace(HV * E) / rank
            aq = trace(AV * E) / rank
            if HV * E == E * hq and AV * E == E * aq:
                h, a = fq(hq), fq(aq)
                assert h + c * a == root
        out.append((f.degree(), rank, root, w, h, a))
    assert Esum == I16
    return out


def quartet(D, c):
    """{pole: weight} over all distinct K_c-eigenvalues on im P_4 if all are rational, else None."""
    br = branch_data(D, c)
    if any(b[0] != 1 for b in br):
        return None
    return {b[2]: b[3] for b in br}


ARCH = {Fr(266, 15): Fr(4), Fr(389, 20): Fr(2), Fr(391, 20): Fr(2), Fr(521, 30): Fr(0)}   # observable_map_search.py
t1 = time.time()
match = [D for D in classes if quartet(D, Fr(1)) == ARCH]
morb = {orbit(D) for D in match}
check(len(match) == 32 and len(morb) == 4 and not (set(match) & O1),
      f'archived quartet (266/15:4, 389/20:2, 391/20:2, 521/30:0) = the K_1 = H + Abar source measure on exactly '
      f'{len(match)} of 768 classes, in {len(morb)} Q24 orbits, none of them the selected orbit 1 '
      f'(Q82 2c re-derived, {time.time() - t1:.1f} s)')

# orbit 1, all c at once: H and Abar act as scalars (h, a) on every K_1-branch
want1 = sorted([(Fr(16), Fr(4, 3), Fr(4)), (Fr(18), Fr(27, 20), Fr(2)), (Fr(18), Fr(33, 20), Fr(2)), (Fr(16), Fr(3, 2), Fr(0))])
ok1, ok2 = True, True
for D in sorted(O1):
    br = branch_data(D, Fr(1))
    trip = sorted((b[4], b[5], b[3]) for b in br)
    ok1 &= all(b[0] == 1 and b[1] == 4 and b[4] is not None for b in br) and trip == want1
    for c in (Fr(2), Fr(1, 3)):
        ok2 &= quartet(D, c) == {h + c * a: w for h, a, w in want1}
check(ok1, 'orbit 1, all 8 classes: four rank-4 branches on which (H, Abar) = (16, 4/3), (18, 27/20), (18, 33/20), '
           '(16, 3/2) with source weights 4, 2, 2, 0; so mu_c = 4d(16+4c/3) + 2d(18+27c/20) + 2d(18+33c/20) for every c')
check(ok2, 'orbit 1: direct recomputation of K_c at c = 2 and c = 1/3 agrees with h + c*a and the same weights')

# ============================================================ B. the six archived values
print('B. the six archived values and h_eff, from the rebuilt measure')


def moments(mu):
    return {k: sum((w * a ** k for a, w in mu), Fr(0) if isinstance(next(iter(mu))[0], Fr) else 0) for k in (-1, 0, 1, 2)}


OBS = {
    'chi': lambda m: m[-1],
    'm1': lambda m: m[1],
    'm2': lambda m: m[2],
    'kappa': lambda m: 1 / m[-1],
    'mean': lambda m: m[1] / m[0],
    'var': lambda m: m[2] / m[0] - (m[1] / m[0]) ** 2,
    'heff': lambda m: m[0] / m[-1],
}
SIX = ('chi', 'm1', 'm2', 'kappa', 'mean', 'var')
mu_arch = [(a, w) for a, w in ARCH.items()]
MA = moments(mu_arch)
vals = {k: f(MA) for k, f in OBS.items()}
claimed_vals = {'chi': Fr(8712570, 20229167), 'm1': Fr(2234, 15), 'm2': Fr(500201, 180), 'kappa': Fr(20229167, 8712570),
                'mean': Fr(1117, 60), 'var': Fr(5627, 7200), 'heff': Fr(80916668, 4356285)}
check(MA[0] == 8 and vals == claimed_vals,
      'm0 = 8; chi = 8712570/20229167, m1 = 2234/15, m2 = 500201/180, kappa = 1/chi, mean = 1117/60, '
      'variance = 5627/7200, h_eff = m0/chi = 80916668/4356285, all exactly as stated')
check(Fr(266, 15) < vals['heff'] < Fr(391, 20), 'h_eff lies strictly between the lowest and highest visible poles')

# ============================================================ C. the axiom table
print('C. Theorem A: every cell, by symbolic identity (holds) or exact counterexample (fails)')
AX = ('G', 'RP', 'CLe', 'CLi', 'N', 'RGc', 'RGi', 'RGW', 'P')
DELTA = {'chi': -1, 'm1': 1, 'm2': 2, 'kappa': 1, 'mean': 1, 'var': 2, 'heff': 1}
x1, x2, y1, y2, u1, u2, v1, v2, t, s = sp.symbols('x1 x2 y1 y2 u1 u2 v1 v2 t s', positive=True)
mu1, mu2 = [(x1, u1), (x2, u2)], [(y1, v1), (y2, v2)]


def symF(F, mu):
    return OBS[F]({k: sum(w * a ** k for a, w in mu) for k in (-1, 0, 1, 2)})


def iszero(e):
    return sp.cancel(sp.together(e)) == 0


T = {F: {} for F in OBS}

# --- G: every F is a function of (m_-1, m0, m1, m2); these moments are invariant under (H,B) -> (U H U^T, U B W)
Kskew = flint.fmpq_mat(5, 5, [0, 1, -2, 0, 1, -1, 0, 1, 3, 0, 2, -1, 0, 1, -1, 0, -3, -1, 0, 2, -1, 0, 1, -2, 0])
I5 = flint.fmpq_mat(5, 5, [1 if i == j else 0 for i in range(5) for j in range(5)])
U = (I5 - Kskew) * (I5 + Kskew).inv()                     # Cayley transform: rational orthogonal
Wsk = flint.fmpq_mat(2, 2, [0, 2, -2, 0])
I2 = flint.fmpq_mat(2, 2, [1, 0, 0, 1])
Wo = (I2 - Wsk) * (I2 + Wsk).inv()
A5m = flint.fmpq_mat(5, 5, [2, 1, 0, -1, 3, 0, 1, 2, 1, 0, 1, 0, 3, 0, 1, -1, 2, 0, 1, 1, 0, 1, 1, 2, 1])
Hg = A5m.transpose() * A5m + I5                           # rational SPD
Bg = flint.fmpq_mat(5, 2, [1, 0, 2, 1, 0, -1, 1, 3, -1, 2])


def mat_moments(H, B):
    Hi = H.inv()
    BT = B.transpose()
    return {-1: fq(trace(BT * Hi * B)), 0: fq(trace(BT * B)), 1: fq(trace(BT * H * B)), 2: fq(trace(BT * H * H * B))}


check(U.transpose() * U == I5 and Wo.transpose() * Wo == I2 and
      mat_moments(U * Hg * U.transpose(), U * Bg * Wo) == mat_moments(Hg, Bg),
      'G: moments m_-1, m0, m1, m2 unchanged under a rational orthogonal U on V and W on the source space')
for F in OBS:
    T[F]['G'] = True

# --- RP: F >= 0 on positive measures (the cone of reflection-positive correlators)
xs = sp.symbols('a1:4', positive=True)
ws = sp.symbols('w1:4', positive=True)
mu3 = list(zip(xs, ws))
m3 = {k: sum(w * a ** k for a, w in mu3) for k in (0, 1, 2)}
var_id = m3[2] / m3[0] - (m3[1] / m3[0]) ** 2 - sum(ws[i] * ws[j] * (xs[i] - xs[j]) ** 2
                                                   for i in range(3) for j in range(i + 1, 3)) / m3[0] ** 2
check(iszero(var_id), 'RP: variance = sum_{i<j} w_i w_j (a_i - a_j)^2 / m0^2 >= 0 (symbolic, 3 atoms); the other six are '
                      'sums or ratios of positive moments')
seed, okrp = 12345, True
for _ in range(300):
    mu = []
    seed = (1103515245 * seed + 12345) % 2 ** 31
    for _k in range(1 + seed % 4):
        seed = (1103515245 * seed + 12345) % 2 ** 31
        a = Fr(1 + seed % 97, 1 + (seed >> 8) % 13)
        seed = (1103515245 * seed + 12345) % 2 ** 31
        mu.append((a, Fr(1 + seed % 11, 1 + (seed >> 8) % 7)))
    mm = moments(mu)
    okrp &= all(OBS[F](mm) >= 0 for F in OBS)
check(okrp, 'RP: all seven are >= 0 on 300 deterministic positive rational measures')
for F in OBS:
    T[F]['RP'] = True

# --- CLe, N, RGc symbolic; RGi and failing CLe/N cells by the archived measure
for F in OBS:
    T[F]['CLe'] = iszero(symF(F, mu1 + mu2) - symF(F, mu1) - symF(F, mu2))
    if not T[F]['CLe']:
        assert OBS[F](moments(mu_arch + mu_arch)) != 2 * vals[F]
    T[F]['N'] = iszero(symF(F, [(a, t * w) for a, w in mu1]) - symF(F, mu1))
    if not T[F]['N']:
        assert OBS[F](moments([(a, 2 * w) for a, w in mu_arch])) != vals[F]
    T[F]['RGc'] = iszero(symF(F, [(s * a, w) for a, w in mu1]) - s ** DELTA[F] * symF(F, mu1))
    T[F]['RGi'] = OBS[F](moments([(2 * a, w) for a, w in mu_arch])) == vals[F]
check(True, 'CLe, N, RGc decided symbolically on generic two-atom measures; failing CLe/N and all RGi cells refuted '
            'exactly on the archived measure (F(2mu) vs 2F(mu), F(2mu) vs F(mu), F(D_2 mu) vs F(mu))')

# --- CLi: holds for functions of a ratio of two additive moments; counterexamples otherwise
c_, A0, A1, B0, B1 = sp.symbols('c A0 A1 B0 B1', positive=True)
cli_mean = iszero((c_ * A0 + c_ * B0) / (A0 + B0) - c_)      # m1 = c m0 on both parts  ->  mean of sum = c
cli_heff = iszero((A0 + B0) / (A0 / c_ + B0 / c_) - c_)      # m_-1 = m0 / c on both parts  ->  h_eff of sum = c
muA = [(Fr(1), Fr(1)), (Fr(3), Fr(1))]
muB = [(Fr(5), Fr(1)), (Fr(7), Fr(1))]
for F in OBS:
    if F == 'mean':
        e1, e2 = [(Fr(1), Fr(1)), (Fr(3), Fr(1))], [(Fr(2), Fr(1))]
        T[F]['CLi'] = cli_mean and OBS[F](moments(e1)) == OBS[F](moments(e2)) == OBS[F](moments(e1 + e2))
    elif F == 'heff':
        e1, e2 = [(Fr(1), Fr(1)), (Fr(3), Fr(1))], [(Fr(3, 2), Fr(1))]
        T[F]['CLi'] = cli_heff and OBS[F](moments(e1)) == OBS[F](moments(e2)) == OBS[F](moments(e1 + e2))
    elif F == 'var':
        assert OBS[F](moments(muA)) == OBS[F](moments(muB)) == 1 and OBS[F](moments(muA + muB)) == 5
        T[F]['CLi'] = False
    else:
        assert OBS[F](moments(mu_arch + mu_arch)) != vals[F]       # F(mu) = F(mu) = c but F(mu + mu) != c
        T[F]['CLi'] = False
check(cli_mean and cli_heff, 'CLi: holds for the mean and h_eff (additive (m0, m1) and (m0, m_-1)); refuted exactly for '
                             'chi, m1, m2, kappa (F(mu + mu) != F(mu)) and the variance (var 1 and 1 -> var 5)')


# --- RGW: explicit Schur complements in an orthogonal, unnormalised basis (rational Gram forms)
def gram_schmidt(vecs):
    """orthogonal (unnormalised) rational basis of span(vecs), in order; vecs are lists of Fractions."""
    out = []
    for v in vecs:
        w = list(v)
        for u in out:
            cu = sum(a * b for a, b in zip(w, u)) / sum(a * a for a in u)
            w = [a - cu * b for a, b in zip(w, u)]
        if any(x != 0 for x in w):
            out.append(w)
    return out


def schur_moments(H, B, Vs_extra):
    """Moments of the source measure after Gaussian integration over V_h = V_s^perp, V_s = span(ran B, Vs_extra).
    Computed from the Gram form M = Q^T H Q in an orthogonal unnormalised basis Q = [Q_s | Q_h]."""
    n, r = H.nrows(), B.ncols()
    cols = [[Fr(int(B[i, j].p), int(B[i, j].q)) for i in range(n)] for j in range(r)]
    Qs = gram_schmidt(cols + Vs_extra)
    std = [[Fr(int(i == j)) for i in range(n)] for j in range(n)]
    Qall = gram_schmidt(Qs + std)
    ks = len(Qs)
    Q = flint.fmpq_mat(n, n, [flint.fmpq(Qall[j][i].numerator, Qall[j][i].denominator) for i in range(n) for j in range(n)])
    M = Q.transpose() * H * Q
    idx_s, idx_h = list(range(ks)), list(range(ks, n))

    def sub(A, I, J):
        return flint.fmpq_mat(len(I), len(J), [A[i, j] for i in I for j in J])
    S = sub(M, idx_s, idx_s) - sub(M, idx_s, idx_h) * sub(M, idx_h, idx_h).inv() * sub(M, idx_h, idx_s)
    Qs_m = sub(Q, list(range(n)), idx_s)
    Ns_inv = (Qs_m.transpose() * Qs_m).inv()
    C = Qs_m.transpose() * B                                   # Q_s^T B
    CT = C.transpose()
    return ({-1: fq(trace(CT * S.inv() * C)), 0: fq(trace(CT * Ns_inv * C)), 1: fq(trace(CT * Ns_inv * S * Ns_inv * C)),
             2: fq(trace(CT * Ns_inv * S * Ns_inv * S * Ns_inv * C))}, S, ks)


# (a) archived measure, rank-1 source: H = diag(266/15, 389/20 x2, 391/20 x2, 521/30), b = (2,1,1,1,1,0)
Hd = flint.fmpq_mat(6, 6, [0] * 36)
for i, v in enumerate((Fr(266, 15), Fr(389, 20), Fr(389, 20), Fr(391, 20), Fr(391, 20), Fr(521, 30))):
    Hd[i, i] = flint.fmpq(v.numerator, v.denominator)
bd = flint.fmpq_mat(6, 1, [2, 1, 1, 1, 1, 0])
before_a = mat_moments(Hd, bd)
after_a, Sa, ksa = schur_moments(Hd, bd, [])
check(before_a == MA, 'rank-1 rational realisation (H diagonal, b = (2,1,1,1,1,0)) has exactly the archived moments')
# (b) generic rational SPD 5x5, rank-2 source, V_s = span(ran B, one extra vector)
before_b = mat_moments(Hg, Bg)
after_b, _, ksb = schur_moments(Hg, Bg, [[Fr(1), Fr(0), Fr(0), Fr(1), Fr(1)]])
# (c) H = [[2,1],[1,2]], B = e1, V_s = span(e1): mu = d1/2 + d3/2  ->  d_{3/2}
H2 = flint.fmpq_mat(2, 2, [2, 1, 1, 2])
b2 = flint.fmpq_mat(2, 1, [1, 0])
before_c = mat_moments(H2, b2)
after_c, _, _ = schur_moments(H2, b2, [])
check(ksb == 3 and all(bf[0] == af[0] and bf[-1] == af[-1] for bf, af in ((before_a, after_a), (before_b, after_b), (before_c, after_c))),
      'RGW: m0 and m_-1 are unchanged by the explicit Schur complement on all three instances (1-dim, 3-of-5-dim, 1-of-2-dim)')
check(after_c == {-1: Fr(2, 3), 0: Fr(1), 1: Fr(3, 2), 2: Fr(9, 4)} and before_c == {-1: Fr(2, 3), 0: Fr(1), 1: Fr(2), 2: Fr(5)},
      'RGW counterexample: H = [[2,1],[1,2]], B = e1: (m1, m2) = (2, 5) -> (3/2, 9/4), m_-1 = 2/3 kept')
h11, h12, h13, h22, h23, h33 = sp.symbols('h11 h12 h13 h22 h23 h33')
Hs = sp.Matrix([[h11, h12, h13], [h12, h22, h23], [h13, h23, h33]])
schur3 = Hs[:2, :2] - Hs[:2, 2:] * Hs[2:, 2:].inv() * Hs[2:, :2]
check((Hs.inv()[:2, :2] - schur3.inv()).applyfunc(lambda e: sp.cancel(sp.together(e))) == sp.zeros(2, 2),
      'RGW, all instances of that shape: (H^-1)_ss = (H/H_hh)^-1 symbolically for a generic symmetric 3x3 with dim V_s = 2')
for F in OBS:
    keep = [OBS[F](bf) == OBS[F](af) for bf, af in ((before_a, after_a), (before_b, after_b), (before_c, after_c))]
    T[F]['RGW'] = all(keep)

# --- P (pole axiom): same lowest atom and weight, different F
pa, pb = [(Fr(1), Fr(1)), (Fr(2), Fr(1))], [(Fr(1), Fr(1)), (Fr(3), Fr(1))]
for F in OBS:
    T[F]['P'] = OBS[F](moments(pa)) == OBS[F](moments(pb))

CLAIM = {   # Theorem A as stated: 1 = P, 0 = -
    'chi':   (1, 1, 1, 0, 0, 1, 0, 1, 0),
    'm1':    (1, 1, 1, 0, 0, 1, 0, 0, 0),
    'm2':    (1, 1, 1, 0, 0, 1, 0, 0, 0),
    'kappa': (1, 1, 0, 0, 0, 1, 0, 1, 0),
    'mean':  (1, 1, 0, 1, 1, 1, 0, 0, 0),
    'var':   (1, 1, 0, 0, 1, 1, 0, 0, 0),
    'heff':  (1, 1, 0, 1, 1, 1, 0, 1, 0),
}
for F in OBS:
    got = tuple(int(bool(T[F][a])) for a in AX)
    check(got == CLAIM[F], f'Theorem A row {F:5s}: {"".join("P" if g else "-" for g in got)} (RGc with Delta = {DELTA[F]})')

# ============================================================ D. Theorem B by enumeration
print('D. Theorem B: all 511 non-empty subsets of the nine axioms')
surv = {}
for k in range(1, 10):
    for S in itertools.combinations(AX, k):
        surv[frozenset(S)] = [F for F in SIX if all(T[F][a] for a in S)]
one = [S for S, v in surv.items() if len(v) == 1]
minimal = [S for S in one if not any(S2 < S for S2 in one)]
check(len(surv) == 511 and sorted((sorted(S), surv[S][0]) for S in minimal) == [(['CLe', 'RGW'], 'chi'), (['CLi'], 'mean')],
      f'exactly two minimal subsets leave exactly one of the six: {{CLi}} -> mean, {{CLe, RGW}} -> chi '
      f'({len(one)} subsets leave exactly one)')
check([a for a in AX if len(surv[frozenset([a])]) == 1] == ['CLi'] and not surv[frozenset(['RGi'])] and
      not surv[frozenset(['P'])] and not surv[frozenset(['RGW', 'N'])],
      'no other single axiom leaves exactly one; none of the six satisfies RGi, or P, or both RGW and N')

# ============================================================ E. Theorem C, the executable steps
print('E. Theorem C: executable steps')
# C1 (=>): a rank-1 source reduces, by RGW onto V_s = span(b), to the single atom m0 * delta_{m0/m_-1}
s_atom = fq(Sa[0, 0]) / MA[0]                            # Schur form at b, divided by |b|^2
check(ksa == 1 and s_atom == vals['heff'] and after_a[0] == 8 and after_a[-1] == MA[-1],
      'C1: the archived measure, realised with r = 1, Schur-reduces onto span(b) to 8*delta_{h_eff}, h_eff = 80916668/4356285 '
      '(the static Schur stiffness of the source line)')
# C4: RGW + P force a constant -- explicit chain between (lambda, w) = (1, 1) and (2, 3) through 10*delta_3
lam, w, M, lp = sp.symbols('lambda w M lp', positive=True)
u = M - w
kap = u / (M / lp - w / lam)


def two_atom(l0, w0, Mv, lpv):
    uu = Mv - w0
    kk = uu / (Mv / lpv - w0 / l0)
    return [(l0, w0), (kk, uu)], kk


chain_ok = True
for l0, w0 in ((Fr(1), Fr(1)), (Fr(2), Fr(3))):
    mu_c, kk = two_atom(l0, w0, Fr(10), Fr(3))
    mm = moments(mu_c)
    chain_ok &= kk > l0 and mm[0] == 10 and mm[-1] == Fr(10, 3)
check(chain_ok and iszero(w / lam + u / kap - M / lp),
      'C4: d_1 + 9 d_{27/7} and 3 d_2 + 7 d_{42/11} share their lowest atom and weight with d_1 and 3 d_2 (P) and both have '
      '(m0, m_-1) = (10, 10/3) = that of 10 d_3 (RGW): so F(d_1) = F(10 d_3) = F(3 d_2); in general kappa = (M-w)/(M/lp - w/lambda) '
      'gives m0 = M, m_-1 = M/lp (symbolic)')
# C5: inside alpha m0 + beta chi, RGc forces alpha*beta = 0
al, be, m0s, mm1 = sp.symbols('alpha beta m0 mm1')
sols = []
for Dl in (-1, 0, 1, 2):
    eqs = [sp.expand(al * m0s + be * mm1 / sv - sp.Integer(sv) ** Dl * (al * m0s + be * mm1)) for sv in (2, 3)]
    co = []
    for e in eqs:
        co += [e.coeff(m0s), e.coeff(mm1)]
    sols.append((Dl, sp.solve(co, [al, be], dict=True)))
rgc_ok = all((Dl == 0 and s_[0] == {be: 0}) or (Dl == -1 and s_[0] == {al: 0}) or (Dl not in (0, -1) and s_[0] == {al: 0, be: 0})
             for Dl, s_ in sols)
check(rgc_ok and all(iszero(symF('chi', mu1 + mu2) - symF('chi', mu1) - symF('chi', mu2)) for _ in [0]),
      'C5: alpha m0 + beta chi is RGW, CLe, RP; with RGc it is alpha m0 (Delta = 0, H-independent) or beta chi (Delta = -1)')
# C6: three CLi power means on the archived data
rms2 = MA[2] / MA[0]
check(len({vals['mean'] ** 2, vals['heff'] ** 2, rms2}) == 3 and vals['heff'] < vals['mean'] and vals['mean'] ** 2 < rms2,
      'C6: power means p = -1, 1, 2 (h_eff < mean < RMS, RMS^2 = 500201/1440) are three different CLi values on the archived data')

# ============================================================ F. the orbit-1 family h_eff(c)
print('F. h_eff(c) on the selected orbit 1')
c = sp.symbols('c', nonnegative=True)


def R(x):
    return sp.Rational(x.numerator, x.denominator)


heff_c = R(sum(wv for _, _, wv in want1)) / sum(R(wv) / (R(h) + c * R(a)) for h, a, wv in want1 if wv)
Nc = 72 * (c + 12) * (3 * c + 40) * (11 * c + 120)
Dc = 1691 * c ** 2 + 40800 * c + 244800
claimed = Nc / Dc
dnum = sp.Poly(sp.expand(sp.diff(Nc, c) * Dc - Nc * sp.diff(Dc, c)), c)     # dh/dc = dnum / Dc^2
check(iszero(heff_c - claimed), 'h_eff(c) = 72(c+12)(3c+40)(11c+120)/(1691c^2 + 40800c + 244800) on orbit 1, for every c >= 0')
check(all(co > 0 for co in dnum.all_coeffs()) and claimed.subs(c, 0) == sp.Rational(288, 17),
      f'strictly increasing on c >= 0 (dh/dc numerator {dnum.as_expr()} has positive coefficients); h_eff(0) = 288/17')
h1 = claimed.subs(c, 1)
check(h1 == sp.Rational(5272488, 287291) and h1 != sp.Rational(80916668, 4356285),
      'at c = 1 (the 2026-11-10 Kbar) the selected-orbit value is 5272488/287291 ~ 18.352, not the archived 18.575')

print(f'\n{NOK[0]} checks passed, {len(FAILS)} failed ({time.time() - t0:.1f} s)')
if FAILS:
    for f in FAILS:
        print('FAILED:', f)
    sys.exit(1)
print('REVIEW CERTIFICATE PASSED: s3.observable_axiom_classification statement re-derived (see REVIEW.md for the nits)')
