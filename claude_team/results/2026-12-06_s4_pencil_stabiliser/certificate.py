#!/usr/bin/env python3
"""Certificate for s4.pencil_stabiliser (P4.3c): the stabiliser of the native pencil N_tau = N_P + tau N_Q in so(20).

Question (s4 RESUME HERE, 2026-12-06 18:10): s4.vc_full_family_stabiliser proved st(N) = c(N) = 0 for N_P and N_Q
separately. Along the real pencil N_tau = N_P + tau N_Q (tau in R, plus tau = infinity = N_Q), where does the
ad-stabiliser st(N_tau) = {Y in so(20) : [Y, span N_tau(R^3)] in span N_tau(R^3)} jump, and does (VC) ever become
solvable there?

Part A  the pencil: N_P, N_Q are block diagonal on R^20 = 1 + E9 + iota3 + O7 (exact projectors over Q(sqrt5)), and
        on iota3 Pi3 N_P Pi3 = phi Pi3 N_Q Pi3, so the iota3 block of N_tau is (phi + tau) Pi3 N_Q Pi3: it vanishes
        exactly at tau = -phi.
Part B  exact ranks over Q(sqrt5) (python-flint, realified) at tau = -phi, -1/phi, 1/phi: dim c = dim st = 6, 3, 9;
        controls tau = phi, 1, -1: dim c = dim st = 0.
Part C  tau = -phi: the common kernel of N_tau(R^3) is exactly 1 + iota3, so c = st = so(1 + iota3) = so(4).
        tau = -1/phi: common kernel = constants; c is a 3-dim subalgebra of so(E9) (the E9 block's centraliser).
        tau = 1/phi: common kernel = 1 + K3, K3 = 3' of O7; c = so(1 + K3) (6) + 3 from the O7 block on O7 - K3.
Part D  NUMERICAL cross-check (float64, not used by Part E): generalized eigenvalues of a random compression of the
        570 x 199 pencil, filtered by the full-system residual, find the same three points.
Part E  EXACT completeness: st(N_tau) is A5-stable and every A5 irrep has a C3-fixed vector, so st != 0 iff it meets
        so(20)^C3 (dim 64). Two integer compressions of the 570 x 73 reduced pencil, realified over Q, give jump
        polynomials q1, q2 (degree 146) with gcd (t^2 - t - 1)(t^2 + t - 1)^5; tau = phi is excluded by Part B. So over
        C the jump set is exactly {-phi, -1/phi, 1/phi}, and (VC) fails on the whole projective pencil.

Exactness: Q(sqrt5) matrices are pairs (A, B) of python-flint fmpq_mat meaning A + B sqrt5; ranks over Q(sqrt5) are
half the Q-rank of the realification. Parts A-C and E are exact; Part D is floating point and labelled so.
"""
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))
from cathedral_engine import geometry as G  # noqa: E402
from cathedral_engine.fields import Q5  # noqa: E402
from flint import fmpq, fmpq_mat  # noqa: E402

CHECKS = []
T0 = time.time()


def ok(cond, msg):
    if not cond:
        raise SystemExit("FAIL: " + msg)
    CHECKS.append(msg)


def q(x):
    x = Fr(x)
    return fmpq(x.numerator, x.denominator)


class KM:
    """matrix A + B sqrt5 over Q(sqrt5), A and B fmpq_mat."""
    __slots__ = ("A", "B")

    def __init__(self, A, B):
        self.A, self.B = A, B

    @staticmethod
    def of(rows):
        rows = [[Q5.coerce(x) for x in r] for r in rows]
        n, m = len(rows), len(rows[0])
        return KM(fmpq_mat(n, m, [q(x.a) for r in rows for x in r]), fmpq_mat(n, m, [q(x.b) for r in rows for x in r]))

    def __add__(s, o):
        return KM(s.A + o.A, s.B + o.B)

    def __sub__(s, o):
        return KM(s.A - o.A, s.B - o.B)

    def __neg__(s):
        return KM(-s.A, -s.B)

    def __mul__(s, o):
        if isinstance(o, KM):
            return KM(s.A * o.A + 5 * (s.B * o.B), s.A * o.B + s.B * o.A)
        o = Q5.coerce(o)
        return KM(s.A * q(o.a) + s.B * (5 * q(o.b)), s.A * q(o.b) + s.B * q(o.a))

    def T(s):
        return KM(s.A.transpose(), s.B.transpose())

    def conj(s):
        return KM(s.A, -s.B)

    def zero(s):
        return s.A == fmpq_mat(s.A.nrows(), s.A.ncols()) and s.B == fmpq_mat(s.B.nrows(), s.B.ncols())

    def entry(s, i, j):
        return Q5(Fr(int(s.A[i, j].p), int(s.A[i, j].q)), Fr(int(s.B[i, j].p), int(s.B[i, j].q)))

    def vec(s):
        return [s.entry(i, j) for i in range(s.A.nrows()) for j in range(s.A.ncols())]

    def tr(s):
        return sum((s.entry(i, i) for i in range(s.A.nrows())), Q5(0))


def frob(X, Y):
    """Frobenius inner product tr(X^T Y)."""
    return (X.T() * Y).tr()


def krank(vectors):
    rows = []
    for v in vectors:
        rows.append([x.a for x in v] + [x.b for x in v])
        rows.append([5 * x.b for x in v] + [x.a for x in v])
    M = fmpq_mat(len(rows), len(rows[0]), [q(x) for r in rows for x in r])
    r = M.rank()
    ok(r % 2 == 0, "K0: realified rank is even")
    return r // 2


def kinv(M):
    n = M.A.nrows()
    R = fmpq_mat(2 * n, 2 * n)
    for i in range(n):
        for j in range(n):
            R[i, j] = M.A[i, j]; R[i, j + n] = 5 * M.B[i, j]
            R[i + n, j] = M.B[i, j]; R[i + n, j + n] = M.A[i, j]
    Ri = R.inv()
    A = fmpq_mat(n, n, [Ri[i, j] for i in range(n) for j in range(n)])
    B = fmpq_mat(n, n, [Ri[i + n, j] for i in range(n) for j in range(n)])
    return KM(A, B)


def br(X, Y):
    return X * Y - Y * X


def permute(X, p):
    """P_g X P_g^T with (P_g x)_{p[i]} = x_i."""
    n = len(p)
    inv = [0] * n
    for i, j in enumerate(p):
        inv[j] = i
    return KM(fmpq_mat(n, n, [X.A[inv[i], inv[j]] for i in range(n) for j in range(n)]),
              fmpq_mat(n, n, [X.B[inv[i], inv[j]] for i in range(n) for j in range(n)]))


def permute_rows(M, p):
    n, m = M.A.nrows(), M.A.ncols()
    inv = [0] * n
    for i, j in enumerate(p):
        inv[j] = i
    return KM(fmpq_mat(n, m, [M.A[inv[i], j] for i in range(n) for j in range(m)]),
              fmpq_mat(n, m, [M.B[inv[i], j] for i in range(n) for j in range(m)]))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def span_stable(basis, img):
    """span(img) = span(basis), both lists of KM of the same size and rank."""
    return krank([X.vec() for X in basis]) == krank([X.vec() for X in basis + img]) == krank([X.vec() for X in img])


# ============================================================================ native data
SYMS = G.ih_symmetries()
ROTS = G.a5_rotations()
VPERM = [g for g, _ in ROTS]
FACES = G.icosahedron()["faces"]
_fidx = {frozenset(f): i for i, f in enumerate(FACES)}


def face_perm(g):
    return tuple(_fidx[frozenset(g[v] for v in f)] for f in FACES)


FPERM = [face_perm(g) for g in VPERM]
V = [tuple(Q5.coerce(x) for x in p) for p in G.vertices("icosahedron")]
CENT = [tuple(V[f[0]][i] + V[f[1]][i] + V[f[2]][i] for i in range(3)) for f in FACES]
INV = [(g, R, s) for g, R, s in SYMS
       if all(Q5.coerce(R[i][j]) == Q5(-1 if i == j else 0) for i in range(3) for j in range(3))]
ok(len(INV) == 1 and INV[0][2] < 0, "I0: exactly one of the 120 icosahedral symmetries is -I (improper)")
VINV = INV[0][0]
PINV = face_perm(VINV)
ok(all(tuple(-x for x in V[k]) == V[VINV[k]] for k in range(12)), "I1: -I maps each vertex to its antipode")
ok(all(PINV[PINV[f]] == f and PINV[f] != f for f in range(20)), "I2: the face inversion P is a fixed-point-free involution")
ok(all(tuple(-x for x in CENT[f]) == CENT[PINV[f]] for f in range(20)), "I3: c_{P f} = -c_f for all 20 faces")
ok(all(tuple(p[PINV[f]] for f in range(20)) == tuple(PINV[p[f]] for f in range(20)) for p in FPERM),
   "I4: P commutes with all 60 rotations on faces (I_h = A5 x <P>, P central)")
ID20 = KM.of([[1 if i == j else 0 for j in range(20)] for i in range(20)])


def Pc(X):
    return permute(X, PINV)


Wl = [[0] * 20 for _ in range(20)]
for i in range(20):
    for j in range(20):
        if i != j:
            common = set(FACES[i]) & set(FACES[j])
            if common:
                n = cross(CENT[i], CENT[j])
                tot = sum((dot(V[k], n) for k in common), Q5(0))
                Wl[i][j] = 0 if tot.is_zero() else tot.sign()
W = KM.of(Wl)
Ph = KM.of(G.icosahedron()["Ph"])
ok((W + W.T()).zero() and all(permute(W, p).vec() == W.vec() for p in FPERM), "W1: W antisymmetric and A5-invariant")
ok((W * W + Ph * Q5(15)).zero(), "W2: W^2 = -15 Ph")
ok((Pc(W) + W).zero(), "I5: P W P = -W (W is I_h-odd: inversion acts on the u(1) = R W by -1)")
ok((Pc(Ph) - Ph).zero(), "I6: P Ph P = Ph (the hidden 8 is I_h-stable)")

O1 = [[[0] * 20 for _ in range(20)] for _ in range(12)]
O2 = [[[0] * 20 for _ in range(20)] for _ in range(12)]
for i in range(20):
    for j in range(20):
        common = set(FACES[i]) & set(FACES[j])
        if i != j and common:
            n = cross(CENT[i], CENT[j])
            for k in common:
                y = dot(V[k], n)
                ok(not y.is_zero(), "N0: orientation sign nonzero")
                (O1 if len(common) == 2 else O2)[k][i][j] = y.sign()
O1m = [KM.of(O) for O in O1]
O2m = [KM.of(O) for O in O2]
ok(all(((Pc(O1m[k]) + O1m[VINV[k]]).zero() and (Pc(O2m[k]) + O2m[VINV[k]]).zero()) for k in range(12)),
   "I7: P O1_k P = -O1_{k'} and P O2_k P = -O2_{k'} (k' = antipode of k; inversion reverses orientation)")
Wsum = O2m[0]
for k in range(1, 12):
    Wsum = Wsum + O2m[k]
ok((Wsum - W).zero(), "N1: W = sum_k O2_k (pentagrams)")


# ============================================================================ helpers for this certificate
import numpy as np  # noqa: E402
from sympy import isprime, sqrt_mod  # noqa: E402

E = [(Q5(1), Q5(0), Q5(0)), (Q5(0), Q5(1), Q5(0)), (Q5(0), Q5(0), Q5(1))]
PAIRS = [(a, b) for a in range(20) for b in range(a + 1, 20)]          # basis E_ab - E_ba of so(20), a < b


def family(Om, x, verts):
    out = None
    for k in range(12):
        term = Om[k] * dot(verts[k], x)
        out = term if out is None else out + term
    return out


def ent(M):
    return [[M.entry(i, j) for j in range(20)] for i in range(20)]


def lin(Nm, x):
    """N(x) from the basis values Nm = [N(e1), N(e2), N(e3)]."""
    out = Nm[0] * Q5(0)
    for s in range(3):
        if not x[s].is_zero():
            out = out + Nm[s] * x[s]
    return out


def ad_rows(Ns):
    """K-rows of the linear map Y -> ([Y, N_j])_{j; p<q}, Y = sum_{a<b} y_ab (E_ab - E_ba).
    ([E_ab - E_ba, N])_pq = d_pa N_bq - d_pb N_aq - N_pa d_bq + N_pb d_aq."""
    rows = []
    for Nj in Ns:
        for (p, qq) in PAIRS:
            r = []
            for (a, b) in PAIRS:
                c = Q5(0)
                if p == a:
                    c = c + Nj[b][qq]
                if p == b:
                    c = c - Nj[a][qq]
                if b == qq:
                    c = c - Nj[p][a]
                if a == qq:
                    c = c + Nj[p][b]
                r.append(c)
            rows.append(r)
    return rows


def with_cols(rows, cols):
    return [r + [col[i] for col in cols] for i, r in enumerate(rows)]


def m_cols(Ns):
    """columns of the 9 unknowns M_ij: equation block j receives -N_i (so [Y, N_j] = sum_i M_ij N_i)."""
    return [[(-Ns[i][p][qq] if jj == j else Q5(0)) for jj in range(3) for (p, qq) in PAIRS]
            for i in range(3) for j in range(3)]


def krank_rows(rows):
    """rank over Q(sqrt5) of a matrix given by K-rows: half the Q-rank of its realification."""
    n = len(rows[0])
    R = []
    for r in rows:
        R.append([q(x.a) for x in r] + [q(5 * x.b) for x in r])
        R.append([q(x.b) for x in r] + [q(x.a) for x in r])
    rk = fmpq_mat(len(R), 2 * n, [x for rr in R for x in rr]).rank()
    ok(rk % 2 == 0, "K0: realified rank is even")
    return rk // 2


def stabiliser(Nm):
    """(dim c(N), dim st(N), entries, rows, rank of the Y-system) for the span of Nm in so(20)."""
    Ns = [ent(M) for M in Nm]
    base = ad_rows(Ns)
    rY = krank_rows(base)
    rF = krank_rows(with_cols(base, m_cols(Ns)))
    return 190 - rY, 199 - rF, Ns, base, rY


def vc_targets(Nm):
    """for each i, the column (N(e_i x e_j))_{j; p<q}: (VC) row i asks for Y with [Y, N(e_j)] = N(e_i x e_j)."""
    out = []
    for i in range(3):
        col = []
        for j in range(3):
            Nk = ent(lin(Nm, cross(E[i], E[j])))
            col += [Nk[p][qq] for (p, qq) in PAIRS]
        out.append(col)
    return out


# ============================================================================ Part A: the pencil and its block structure
NP = [family(O1m, e, V) for e in E]
NQ = [family(O2m, e, V) for e in E]
PHI = Q5(Fr(1, 2), Fr(1, 2))
ok(PHI * PHI == PHI + Q5(1), "A0: phi = (1 + sqrt5)/2 satisfies phi^2 = phi + 1")


def pencil(tau):
    return [NP[j] + NQ[j] * tau for j in range(3)]


ok(all((X + X.T()).zero() for X in NP + NQ), "A1: N_P(e_j), N_Q(e_j) antisymmetric, so N_tau(x) in so(20) for all tau")
Pm = KM.of([[1 if PINV[j] == i else 0 for j in range(20)] for i in range(20)])
P1 = KM.of([[Fr(1, 20)] * 20 for _ in range(20)])
Pev = (ID20 + Pm) * Q5(Fr(1, 2))
Pod = (ID20 - Pm) * Q5(Fr(1, 2))
Cm = KM.of([[CENT[f][i] for i in range(3)] for f in range(20)])
CtC = Cm.T() * Cm
cc = CtC.entry(0, 0)
ok(all(CtC.entry(i, j) == (cc if i == j else Q5(0)) for i in range(3) for j in range(3)) and cc > 0,
   f"A2: the face-centroid matrix C (20 x 3) has C^T C = {cc} I (A5 Schur), so Pi3 = C C^T / c projects onto iota3")
Pi3 = Cm * Cm.T() * cc.inverse()
PE = Pev - P1
PO = Pod - Pi3
PRJ = {"1": P1, "E9": PE, "iota3": Pi3, "O7": PO}
ok(all(((X * X - X).zero() and (X - X.T()).zero()) for X in PRJ.values()), "A3: the four projectors are orthogonal projectors")
ok(all((PRJ[a] * PRJ[b]).zero() for a in PRJ for b in PRJ if a != b), "A4: the four projectors are mutually orthogonal")
ok((P1 + PE + Pi3 + PO - ID20).zero(), "A5: they sum to the identity: R^20 = 1 + E9 + iota3 + O7")
ok([PRJ[k].tr() for k in PRJ] == [Q5(1), Q5(9), Q5(3), Q5(7)], "A6: ranks 1, 9, 3, 7")
for nm, Nm in (("N_P", NP), ("N_Q", NQ)):
    ok(all((sum((PRJ[k] * X * PRJ[k] for k in ("E9", "iota3", "O7")), X * Q5(0)) - X).zero() for X in Nm),
       f"A7[{nm}]: N(e_j) is block diagonal on 1 + E9 + iota3 + O7 (zero on the constants), so every N_tau is")
ok(all((Pi3 * NP[j] * Pi3 - Pi3 * NQ[j] * Pi3 * PHI).zero() and not (Pi3 * NQ[j] * Pi3).zero() for j in range(3)),
   "A8: Pi3 N_P Pi3 = phi Pi3 N_Q Pi3 != 0, so the iota3 block of N_tau is (phi + tau) Pi3 N_Q Pi3: zero iff tau = -phi")

# ============================================================================ Part B: exact dimensions along the pencil
EXC = {"-phi": (-PHI, 6), "-1/phi": (Q5(1) - PHI, 3), "1/phi": (PHI - Q5(1), 9)}
CTRL = {"phi": PHI, "1": Q5(1), "-1": Q5(-1)}
ok((Q5(1) - PHI) * (-PHI) == Q5(1) and (PHI - Q5(1)) * PHI == Q5(1), "B0: 1 - phi = -1/phi and phi - 1 = 1/phi")
DIMS = {}
for nm, (tau, d) in EXC.items():
    dc, dst, Ns, base, rY = stabiliser(pencil(tau))
    DIMS[nm] = (dc, dst)
    print(f"    tau = {nm}: dim c = {dc}, dim st = {dst}")
    ok(dc == d and dst == d, f"B1[{nm}]: at tau = {nm}, dim c(N_tau) = dim st(N_tau) = {d} (exact rank over Q(sqrt5))")
    ok(dst == dc, f"B2[{nm}]: st = c at tau = {nm}: rho(st) = 0, so no element of so(20) rotates span N_tau; (VC) fails")
for nm, tau in CTRL.items():
    dc, dst, Ns, base, rY = stabiliser(pencil(tau))
    ok(dc == 0 and dst == 0, f"B3[{nm}]: control tau = {nm}: c = st = 0 (exact)")


# ============================================================================ Part C: where the jumps live
def ker_dim(Nm):
    """dimension of the common kernel of N(e_1), N(e_2), N(e_3) acting on R^20."""
    rows = [[X.entry(i, j) for j in range(20)] for X in Nm for i in range(20)]
    return 20 - krank_rows(rows)


def cent_dim(Nm):
    return 190 - krank_rows(ad_rows([ent(M) for M in Nm]))


Nm = pencil(-PHI)
ok(ker_dim(Nm) == 4 and all((X * (P1 + Pi3)).zero() for X in Nm),
   "C1: at tau = -phi the common kernel of N_tau(R^3) is exactly 1 + iota3 (dim 4)")
ok(DIMS["-phi"][0] == 6, "C2: so(1 + iota3) = so(4) (dim 6) commutes with N_tau and dim c = 6, so c = st = so(1 + iota3)")
KER, BC = {}, {}
for nm in ("-1/phi", "1/phi"):
    Nm = pencil(EXC[nm][0])
    FE = [PE * X * PE for X in Nm]
    FO = [PO * X * PO for X in Nm]
    KER[nm] = (ker_dim(Nm), ker_dim(FE) - 11, ker_dim(FO) - 13)
    BC[nm] = (cent_dim(FE), cent_dim(FO))
    print(f"    tau = {nm}: common kernel {KER[nm][0]}, in-block kernels E9 {KER[nm][1]}, O7 {KER[nm][2]}; "
          f"dim c(E9-block family) = {BC[nm][0]}, dim c(O7-block family) = {BC[nm][1]} (in so(20))")
ok(KER["-1/phi"] == (1, 0, 0),
   "C3: at tau = -1/phi the common kernel is the constants only; the E9 and O7 blocks have zero in-block common kernel")
ok(BC["-1/phi"][0] - 55 == 3 == DIMS["-1/phi"][0],
   "C4: at tau = -1/phi, c(E9 block) in so(20) = so(11 complement) + 3, and dim c(N_tau) = 3: the whole centraliser is "
   "c(N_tau) = c_so(E9)(E9 block), a 3-dim A5-stable subalgebra of so(E9)")
ok(KER["1/phi"] == (4, 0, 3),
   "C5: at tau = 1/phi the common kernel is 1 + K3 with K3 = a 3-dim subspace of O7 killed by the O7 block (A5-stable, "
   "so K3 is the 3' of O7 = 3' + 4); the E9 block has zero in-block common kernel")
ok(BC["1/phi"][1] - 120 == 3 and BC["1/phi"][0] - 55 == 0,
   "C6: at tau = 1/phi, c(O7 block) in so(20) = so(16 = kernel) + 3 (the O7 block acts on the 4-dim O7 - K3 with a "
   "3-dim centraliser there), c(E9 block) = so(11) only; with so(1 + K3) (dim 6) this accounts for dim c = 9")

# ============================================================================ Part D: NUMERICAL location of all jumps
s5 = 5 ** 0.5


def flt(rows):
    return np.array([[float(Fr(x.a)) + float(Fr(x.b)) * s5 for x in r] for r in rows])


A0 = flt(with_cols(ad_rows([ent(M) for M in NP]), m_cols([ent(M) for M in NP])))
A1 = flt(with_cols(ad_rows([ent(M) for M in NQ]), m_cols([ent(M) for M in NQ])))
rng = np.random.default_rng(20261206)
Cr = rng.standard_normal((199, 570))
taus = -np.linalg.eigvals(np.linalg.solve(Cr @ A1, Cr @ A0))
phi = (1 + s5) / 2
TARGET = {"-phi": -phi, "-1/phi": -1 / phi, "1/phi": 1 / phi}
hits = {k: 0 for k in TARGET}
worst_hit, best_miss = 0.0, np.inf
for tval in taus:
    sv = np.linalg.svd(A0 + tval * A1, compute_uv=False)
    r = sv[-1] / sv[0]
    near = [k for k, v in TARGET.items() if abs(tval - v) < 1e-6]
    if near:
        hits[near[0]] += 1
        worst_hit = max(worst_hit, r)
    else:
        best_miss = min(best_miss, r)
print(f"    numerical: candidates near (-phi, -1/phi, 1/phi): {tuple(hits.values())}; worst residual there {worst_hit:.1e}; "
      f"smallest residual elsewhere {best_miss:.1e}")
ok(worst_hit < 1e-10 and best_miss > 1e-6,
   "D1 (NUMERICAL, float64, not a proof): every generalized eigenvalue of the compressed pencil away from -phi, -1/phi, "
   "1/phi has full-system residual > 1e-6, so these three are the only complex tau with st(N_tau) != 0 found")
ok(tuple(hits.values()) == (6, 3, 9), "D2 (NUMERICAL): candidate counts at the three points equal the exact dims 6, 3, 9")

# ============================================================================ Part E: EXACT completeness (C3 reduction)
# st(N_tau) is A5-stable (span N_tau is), and every irrep of A5 has a nonzero C3-fixed vector (dim R^C3 = 1, 1, 1, 2, 1
# for 1, 3, 3', 4, 5). So st(N_tau) != 0 iff st(N_tau) meets so(20)^C3, over R and over C. Reduce to Y in so(20)^C3.
import random  # noqa: E402
from flint import fmpq_poly  # noqa: E402

G3 = [p for (g, R), p in zip(ROTS, FPERM) if sum((Q5.coerce(R[i][i]) for i in range(3)), Q5(0)).is_zero()]
ok(len(G3) == 20, "E0: A5 has exactly 20 rotations of order 3 (trace 0) on R^3")
g3 = G3[0]
ok(all(g3[g3[g3[f]]] == f for f in range(20)) and sum(1 for f in range(20) if g3[f] == f) == 2,
   "E1: the chosen C3 acts on the faces with order 3, fixing exactly the 2 faces on its axis")
PIDX = {pr: i for i, pr in enumerate(PAIRS)}
seen, TCOLS = set(), []
for i0 in range(190):
    if i0 in seen:
        continue
    vec, x, sg = {}, i0, 1
    for _ in range(3):
        vec[x] = vec.get(x, 0) + sg
        seen.add(x)
        a, b = PAIRS[x]
        a2, b2 = g3[a], g3[b]
        x, sg = (PIDX[(a2, b2)], sg) if a2 < b2 else (PIDX[(b2, a2)], -sg)
    ok(x == i0 and sg == 1, "E2: each C3-orbit sum on the basis E_ab - E_ba closes up with sign +1")
    TCOLS.append(vec)
ok(len(TCOLS) == 64, "E3: so(20)^C3 has dimension 64 (1 fixed pair + 63 orbits of size 3) = 1 + 12 + 12 + 2*13 + 13")
NC = len(TCOLS) + 9
T = fmpq_mat(199, NC)
for c, vec in enumerate(TCOLS):
    for r, v in vec.items():
        T[r, c] = v
for k in range(9):
    T[190 + k, len(TCOLS) + k] = 1


def split(rows):
    return (fmpq_mat(len(rows), len(rows[0]), [q(x.a) for r in rows for x in r]),
            fmpq_mat(len(rows), len(rows[0]), [q(x.b) for r in rows for x in r]))


FULL = {nm: split(with_cols(ad_rows([ent(M) for M in Nm]), m_cols([ent(M) for M in Nm]))) for nm, Nm in (("P", NP), ("Q", NQ))}
RED = {nm: (Aa * T, Ab * T) for nm, (Aa, Ab) in FULL.items()}


def realify(Xa, Xb):
    n, m = Xa.nrows(), Xa.ncols()
    R = fmpq_mat(2 * n, 2 * m)
    for i in range(n):
        for j in range(m):
            R[i, j] = Xa[i, j]; R[i, j + m] = 5 * Xb[i, j]
            R[i + n, j] = Xb[i, j]; R[i + n, j + m] = Xa[i, j]
    return R


def jump_poly(seed):
    """charpoly of -R1^{-1} R0 for a random integer compression C (NC x 570) of the pencil A_P + tau A_Q,
    realified over Q. Its roots are the tau with det(C A_P + tau C A_Q) = 0 or its Galois conjugate = 0."""
    rnd = random.Random(seed)
    C = fmpq_mat(NC, 570, [rnd.randint(-3, 3) for _ in range(NC * 570)])
    R0 = realify(C * RED["P"][0], C * RED["P"][1])
    R1 = realify(C * RED["Q"][0], C * RED["Q"][1])
    ok(R1.det() != 0, f"E4[{seed}]: the compressed N_Q block C A_Q (realified, {2 * NC} x {2 * NC}) is invertible, so "
                      "st(N_Q)^C3 = 0 again and the tau-polynomial below has full degree")
    return (-(R1.solve(R0))).charpoly()


q1, q2 = jump_poly(1), jump_poly(2)
g = q1.gcd(q2)
f1 = fmpq_poly([-1, 1, 1])   # tau^2 + tau - 1: roots 1/phi, -phi
f2 = fmpq_poly([-1, -1, 1])  # tau^2 - tau - 1: roots phi, -1/phi
fac = g.factor()[1]
print(f"    exact: deg q1 = {q1.degree()}, deg q2 = {q2.degree()}, gcd = {[(str(p), e) for p, e in fac]}")
ok(g.degree() > 0 and all(p in (f1, f2) for p, e in fac),
   "E5: gcd over Q of the two compressed jump polynomials is (tau^2 + tau - 1)^a (tau^2 - tau - 1)^b: every complex tau "
   "with st(N_tau) != 0 lies in {-phi, 1/phi, phi, -1/phi} (the roots of either pencil or its Galois conjugate)")
ok(DIMS["-phi"][1] > 0 and DIMS["-1/phi"][1] > 0 and DIMS["1/phi"][1] > 0,
   "E6: THEOREM (exact): over C, st(N_tau) != 0 exactly for tau in {-phi, -1/phi, 1/phi}; tau = phi is excluded by B3, "
   "tau = infinity (N_Q) by E4, and the three jumps are realised (B1). So (VC) fails on the whole projective pencil")

print(f"PASS s4.pencil_stabiliser: {len(CHECKS)} named checks ({len(set(CHECKS))} distinct), {time.time() - T0:.1f} s")
print("  exact: N_P + tau N_Q block diagonal on 1+E9+iota3+O7; iota3 block (phi+tau) Pi3 N_Q Pi3;")
print("  exact: dim c = dim st = 6, 3, 9 at tau = -phi, -1/phi, 1/phi (so(1+iota3); 3 in so(E9); so(1+K3) + 3), 0 at phi, 1, -1;")
print("  exact (Part E): no other complex tau has st != 0, so (VC) fails on the whole pencil; Part D is a float64 cross-check.")
