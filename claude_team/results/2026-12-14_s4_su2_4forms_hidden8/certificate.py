#!/usr/bin/env python3
"""Certificate for s4.su2_4forms_hidden8 (P4.3, the su(2): A5-invariant and native forms on the hidden 8).

Question (s4 RESUME 2026-12-13 23:05): restrict the native A5-orbit 4-forms on R^20 to the hidden 8 H. Is the
quaternionic-Kaehler form Omega_f3 (stabiliser sp(1) + sp(2) with f3 as its sp(1) ideal) among them? What are the
so(H)-stabilisers of the native forms, and which act irreducibly on H?

Part A  exact rational frame of H (Ph is rational), coordinates, two generators of A5, so(4)_V := f3 + f4 with a
        RATIONAL basis {Re f3, Im f3} (f4 = conj f3), the quaternion relations of f3 and f4.
Part B  every degree k = 1..8: (Lambda^k H*)^A5 = (Lambda^k H*)^{so(4)_V} exactly (three exact ranks per k);
        Poincare polynomial 1 + t^2 + 6 t^4 + t^6 + t^8.
Part C  the A5-orbit 4-forms on the 4845 face quadruples (nonzero ones = a basis of (Lambda^4 R^20)^A5, checked by
        the exact character), restricted to H by exact 4x4 minors: rank of the image in the 6-dim space.
Part D  named forms: w_W^2, Omega_f3, Omega_f4 = conj Omega_f3. All lie in the J-invariant (weight-0) plane
        ker(W) of the 6-dim space; Omega_f3 is not proportional to any rational form; it is a Q(sqrt5)-combination
        of native forms.
Part E  stabilisers in so(H) (dim 28): every nonzero native orbit form (exact dim, irreducibility on H by the
        self-adjoint commutant, f3/f4 ideal flags, Galois symmetry f3-ideal <=> f4-ideal); w_W^2, Omega_f3, Omega_f4;
        the weight-0 plane classified by three exact linear conditions.

Exactness: rationals (python-flint fmpq_mat, Python ints for the minors) and Q(sqrt5) as pairs (A, B) = A + sqrt5 B,
ranks over Q(sqrt5) by realification (rank of [[A, B], [5B, A]] / 2).
"""
import contextlib
import io
import itertools
import runpy
import time
from math import lcm
from pathlib import Path

T0 = time.time()
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    cc = runpy.run_path(str(REPO / "claude_team/results/2026-12-13_s4_centraliser_w_colour_3form/certificate.py"))
_last = [ln for ln in _buf.getvalue().splitlines() if ln.startswith("PASS s4.centraliser_w_colour_3form")]
print(f"[{time.time() - T0:.1f}s] chained: {_last[0] if _last else 'FAILED'}")
if not _last:
    raise SystemExit("FAIL: chained certificate s4.centraliser_w_colour_3form did not pass")

g = cc["g"]
F3, F4, FH, Ph, W = cc["F3"], cc["F4"], cc["FH"], cc["Ph"], cc["W"]
FPERM = g["FPERM"]
from flint import fmpq, fmpq_mat  # noqa: E402

CHECKS = []


def ok(cond, msg):
    if not cond:
        raise SystemExit("FAIL: " + msg)
    CHECKS.append(msg)


Z0 = fmpq(0)


def zmat(r, c):
    return fmpq_mat(r, c)


def is0(M):
    return M == zmat(M.nrows(), M.ncols())


def stack(blocks):
    """vertical stack of fmpq_mat blocks with equal column count."""
    c = blocks[0].ncols()
    rows = sum(b.nrows() for b in blocks)
    out = zmat(rows, c)
    r0 = 0
    for b in blocks:
        for i in range(b.nrows()):
            for j in range(c):
                out[r0 + i, j] = b[i, j]
        r0 += b.nrows()
    return out


def cols_to_mat(vecs, n):
    """n x len(vecs) matrix whose columns are the given length-n lists."""
    M = zmat(n, len(vecs))
    for j, v in enumerate(vecs):
        for i in range(n):
            M[i, j] = v[i]
    return M


def nullspace(M):
    """basis (lists of fmpq) of {x : M x = 0} over Q via rref."""
    R, r = M.rref()
    n = M.ncols()
    piv, row = [], 0
    for c in range(n):
        if row < r and R[row, c] != 0:
            piv.append(c)
            row += 1
    out = []
    for f in [c for c in range(n) if c not in piv]:
        v = [Z0] * n
        v[f] = fmpq(1)
        for i, pc in enumerate(piv):
            v[pc] = -R[i, f]
        out.append(v)
    return out


def krank_ab(vecs):
    """rank over Q(sqrt5) of vectors given as pairs (A, B) of equal-length fmpq lists, v = A + sqrt5 B."""
    if not vecs:
        return 0
    n = len(vecs[0][0])
    M = zmat(2 * len(vecs), 2 * n)
    for t, (A, B) in enumerate(vecs):
        for i in range(n):
            M[2 * t, i], M[2 * t, n + i] = A[i], B[i]
            M[2 * t + 1, i], M[2 * t + 1, n + i] = 5 * B[i], A[i]
    r = M.rank()
    ok(r % 2 == 0, "K0: realified rank is even")
    return r // 2


def flat(M):
    return [M[i, j] for i in range(M.nrows()) for j in range(M.ncols())]


# ============================================================================ Part A: rational frame of H
ok(all(is0(c.B) for c in FH) and len(FH) == 8, "A1: the 8 chained H-columns are rational (Ph is rational)")
BH = fmpq_mat(20, 8, [FH[j].A[i, 0] for i in range(20) for j in range(8)])
BHT = BH.transpose()
G = BHT * BH
Gi = G.inv()
ok(BH.rank() == 8 and is0(Ph.B) and Ph.A * BH == BH, "A2: the frame spans H = im Ph (rank 8, Ph BH = BH)")


def cq(X):
    """coordinates of X (fmpq_mat 20x20, preserving H): X BH = BH M."""
    M = Gi * BHT * X * BH
    ok(BH * M == X * BH, "A3: the operator preserves H; exact coordinates")
    return M


def pmat(p):
    M = zmat(20, 20)
    for i in range(20):
        M[p[i], i] = 1
    return M


def order(p):
    k, q = 1, list(p)
    while q != list(range(20)):
        q = [p[i] for i in q]
        k += 1
    return k


GEN = None
for p2 in FPERM:
    if order(p2) != 2:
        continue
    for p3 in FPERM:
        if order(p3) == 3 and order([p2[p3[i]] for i in range(20)]) == 5:
            GEN = (p2, p3)
            break
    if GEN:
        break
ok(GEN is not None, "A4: generators a (order 2), b (order 3) with ab of order 5 exist among the 60 face rotations; "
                    "they generate A5 (a nontrivial quotient of <a,b | a^2, b^3, (ab)^5> = A5, which is simple)")
RG = [cq(pmat(p)) for p in GEN]
ok(all(R.transpose() * G * R == G for R in RG), "A5: the generators act on H orthogonally for the face inner product G")
MW = cq(W.A)
ok(is0(W.B) and MW * MW == -15 * fmpq_mat(8, 8, [int(i == j) for i in range(8) for j in range(8)]),
   "A6: W is rational and W^2 = -15 on H (J = W/sqrt15)")
M3 = [(cq(X.A), cq(X.B)) for X in F3]                 # f3 = A + sqrt5 B in H-coordinates
M4 = [(cq(X.A), cq(X.B)) for X in F4]
ok(all(a4 == a3 and b4 == -b3 for (a3, b3), (a4, b4) in zip(M3, M4)),
   "A7: f4 = conj f3 (Galois sqrt5 -> -sqrt5) in the rational frame (chained C4/C5b: f4 is the 3'-typed su(2))")
SO4V = [a for a, _ in M3] + [b for _, b in M3]
ok(cols_to_mat([flat(X) for X in SO4V], 64).rank() == 6,
   "A8: Re f3, Im f3 (6 rational matrices) are independent; over Q(sqrt5) they span f3 + f4 = so(4)_V (dim 6)")
ok(all((G * X).transpose() == -(G * X) for X in SO4V) and all(X * MW == MW * X for X in SO4V)
   and all(X * R == R * X for X in SO4V for R in [MW]),
   "A9: so(4)_V lies in so(H) and commutes with W")


def kmul(P, Q):
    (a, b), (c, d) = P, Q
    return (a * c + 5 * (b * d), a * d + b * c)


ID8 = fmpq_mat(8, 8, [int(i == j) for i in range(8) for j in range(8)])


def pos(a, b):
    """a + b sqrt5 > 0 (a, b rational)."""
    if a >= 0 and b >= 0:
        return a != 0 or b != 0
    if a > 0 > b:
        return a * a > 5 * b * b
    if b > 0 > a:
        return 5 * b * b > a * a
    return False


for nm, MM in (("f3", M3), ("f4", M4)):
    sq = [kmul(x, x) for x in MM]
    la, lb = -sq[0][0][0, 0], -sq[0][1][0, 0]
    ok(all(A == -la * ID8 and B == -lb * ID8 for A, B in sq) and pos(la, lb),
       f"A10[{nm}]: each basis element X_a of {nm} satisfies X_a^2 = -lambda on H with one lambda = {la} + {lb} sqrt5 > 0: "
       f"X_a/sqrt(lambda) are complex structures")
    ok(all(is0(kmul(MM[a], MM[b])[0] + kmul(MM[b], MM[a])[0]) and is0(kmul(MM[a], MM[b])[1] + kmul(MM[b], MM[a])[1])
           for a in range(3) for b in range(3) if a != b),
       f"A11[{nm}]: X_a X_b = -X_b X_a for a != b: {nm} acts on H as the imaginary quaternions (H = H^2)")
print(f"[{time.time() - T0:.1f}s] Part A done")

# ============================================================================ Part B: invariant forms, every degree
SUB = {k: list(itertools.combinations(range(8), k)) for k in range(9)}
IDX = {k: {s: n for n, s in enumerate(SUB[k])} for k in range(9)}


def inv_sign(seq):
    s = 1
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            if seq[i] > seq[j]:
                s = -s
    return s


def deriv(M, k):
    """matrix of T -> X.T on Lambda^k H*, T_S = T(b_S); X b_j = sum_i M[i,j] b_i; (X.T)(..) = -sum_t T(..X u_t..)."""
    n = len(SUB[k])
    D = zmat(n, n)
    for r, S in enumerate(SUB[k]):
        for t in range(k):
            st = S[t]
            for i in range(8):
                m = M[i, st]
                if m == 0 or (i in S and i != st):
                    continue
                seq = list(S)
                seq[t] = i
                D[r, IDX[k][tuple(sorted(seq))]] -= m * inv_sign(seq)
    return D


def pullback(R, k):
    """(R*T)_S = T(R b_S) = sum_S' det R[S', S] T_S'."""
    n = len(SUB[k])
    P = zmat(n, n)
    for a, S in enumerate(SUB[k]):
        for b, S2 in enumerate(SUB[k]):
            P[a, b] = fmpq_mat(k, k, [R[i, j] for i in S2 for j in S]).det()
    return P


POINC = {}
FIX4 = None
for k in range(1, 9):
    n = len(SUB[k])
    Ik = fmpq_mat(n, n, [int(i == j) for i in range(n) for j in range(n)])
    grp = stack([pullback(R, k) - Ik for R in RG])
    lie = stack([deriv(X, k) for X in SO4V])
    rg, rl, rj = grp.rank(), lie.rank(), stack([grp, lie]).rank()
    ok(rg == rl == rj, f"B1[k={k}]: on Lambda^{k} H* the A5-fixed space, the so(4)_V-kernel and their intersection all "
                       f"have dimension {n - rg}: (Lambda^{k} H*)^A5 = (Lambda^{k} H*)^so(4)_V")
    POINC[k] = n - rg
    if k == 4:
        FIX4 = (grp, lie)
print("    dim (Lambda^k H*)^A5, k = 1..8:", POINC)
ok(POINC == {1: 0, 2: 1, 3: 0, 4: 6, 5: 0, 6: 1, 7: 0, 8: 1},
   "B2: Poincare polynomial of the A5-invariant forms on H: 1 + t^2 + 6 t^4 + t^6 + t^8 (exact)")
print(f"[{time.time() - T0:.1f}s] Part B done")

# ============================================================================ Part C: native 4-forms restricted to H
where, ORB = {}, []
for quad in itertools.combinations(range(20), 4):
    if quad in where:
        continue
    terms, even = {}, True
    for p in FPERM:
        img = [p[x] for x in quad]
        srt = tuple(sorted(img))
        sg = inv_sign(img)
        if srt in terms and terms[srt] != sg:
            even = False
        terms[srt] = sg
        where[srt] = len(ORB)
    ORB.append({"rep": quad, "terms": terms, "even": even})
NE = [o for o in ORB if o["even"]]


def lam4(c1, c2, c3, c4):
    return (c1 ** 4 - 6 * c1 * c1 * c2 + 3 * c2 * c2 + 8 * c1 * c3 - 6 * c4) / 24


def nfix(p, m):
    q = list(range(20))
    for _ in range(m):
        q = [p[i] for i in q]
    return sum(1 for i in range(20) if q[i] == i)


dimL4 = sum(lam4(*(nfix(p, m) for m in (1, 2, 3, 4))) for p in FPERM) / 60
print(f"    {len(ORB)} A5-orbits on face quadruples, {len(NE)} with nonzero oriented sum; character dim {dimL4}")
ok(sum(len(o["terms"]) for o in ORB) == 4845 and dimL4 == len(NE),
   f"C1: the {len(NE)} nonzero A5-orbit 4-forms are a basis of (Lambda^4 R^20)^A5 (exact character = {len(NE)})")
den = lcm(*[int(BH[i, j].q) for i in range(20) for j in range(8)])
BI = [[int((BH[i, j] * den).p) for j in range(8)] for i in range(20)]
CP = list(itertools.combinations(range(8), 2))
CPI = {c: n for n, c in enumerate(CP)}
M2 = {}
for r1, r2 in itertools.combinations(range(20), 2):
    a, b = BI[r1], BI[r2]
    M2[(r1, r2)] = [a[c1] * b[c2] - a[c2] * b[c1] for c1, c2 in CP]
SPL = []
for (s0, s1, s2, s3) in SUB[4]:
    SPL.append([(1, CPI[(s0, s1)], CPI[(s2, s3)]), (-1, CPI[(s0, s2)], CPI[(s1, s3)]), (1, CPI[(s0, s3)], CPI[(s1, s2)]),
                (1, CPI[(s1, s2)], CPI[(s0, s3)]), (-1, CPI[(s1, s3)], CPI[(s0, s2)]), (1, CPI[(s2, s3)], CPI[(s0, s1)])])


def minors_row(quad):
    x, y = M2[(quad[0], quad[1])], M2[(quad[2], quad[3])]
    return [sum(sg * x[i] * y[j] for sg, i, j in spl) for spl in SPL]


BIM = fmpq_mat(20, 8, [BI[i][j] for i in range(20) for j in range(8)])
for quad in [(0, 1, 2, 3), (2, 7, 11, 19), (4, 9, 13, 16)]:
    mr = minors_row(quad)
    ok(all(fmpq_mat(4, 4, [BIM[i, j] for i in quad for j in S]).det() == mr[n] for n, S in enumerate(SUB[4])),
       "C2: the Laplace 2+2 expansion of the 4x4 minors agrees with flint det (spot check)")
MIN = {quad: minors_row(quad) for quad in itertools.combinations(range(20), 4)}
RV = []
for o in NE:
    v = [0] * 70
    for srt, sg in o["terms"].items():
        mr = MIN[srt]
        for n in range(70):
            v[n] += sg * mr[n]
    RV.append([fmpq(x) for x in v])
grp4, lie4 = FIX4
ok(all(is0(grp4 * cols_to_mat([v], 70)) and is0(lie4 * cols_to_mat([v], 70)) for v in RV),
   "C3: every restricted native 4-form lies in (Lambda^4 H*)^A5 and is killed by so(4)_V (B1 at k = 4)")
nz = [i for i, v in enumerate(RV) if any(x != 0 for x in v)]
rkN = cols_to_mat(RV, 70).rank()
print(f"    restricted native forms: {len(nz)} nonzero of {len(RV)}; rank of the image = {rkN}")
ok(rkN == 6, "C4: the native orbit 4-forms restrict ONTO (Lambda^4 H*)^A5 (exact rank 6 = B2)")
print(f"[{time.time() - T0:.1f}s] Part C done")

# ============================================================================ Part D: named forms
BHd = BH * den                                          # the integer frame used for RV (b' = den b)


def omega(MAB):
    """2-form (b'_i, b'_j) -> <b'_i, X b'_j> for X = A + sqrt5 B on R^20 (fmpq_mat pair)."""
    A, B = MAB
    return (BHd.transpose() * A * BHd, BHd.transpose() * B * BHd)


def wsq(O):
    """(O ^ O)/2 on SUB[4]: O_ij O_kl - O_ik O_jl + O_il O_jk, O = A + sqrt5 B."""
    A, B = O

    def m(P, Q, i, j, k, l):
        return P[i, j] * Q[k, l] - P[i, k] * Q[j, l] + P[i, l] * Q[j, k]
    ra = [m(A, A, *S) + 5 * m(B, B, *S) for S in SUB[4]]
    rb = [m(A, B, *S) + m(B, A, *S) for S in SUB[4]]
    return ra, rb


def addv(u, v):
    return [a + b for a, b in zip(u[0], v[0])], [a + b for a, b in zip(u[1], v[1])]


OW = wsq(omega((W.A, W.B)))
O3 = wsq(omega((F3[0].A, F3[0].B)))
for a in (1, 2):
    O3 = addv(O3, wsq(omega((F3[a].A, F3[a].B))))
O4 = (O3[0], [-x for x in O3[1]])
ok(all(x == 0 for x in OW[1]), "D1: w_W^2 is rational")
for nm, (A, B) in (("w_W^2", OW), ("Omega_f3", O3)):
    for part in (A, B):
        ok(is0(grp4 * cols_to_mat([part], 70)), f"D2[{nm}]: {nm} is A5-invariant on H (both Q-parts)")
ok(krank_ab([O3, O4]) == 2,
   "D3: Omega_f3 and Omega_f4 = conj Omega_f3 are independent over Q(sqrt5): Omega_f3 is not a multiple of any rational "
   "(in particular of any native) form")
ok(krank_ab([(v, [Z0] * 70) for v in RV] + [O3]) == 6,
   "D4: Omega_f3 (and Omega_f4) is a Q(sqrt5)-linear combination of native orbit forms (C4), with irrational weights (D3)")
DW = deriv(MW, 4)
basis6 = nullspace(stack([grp4]))
ok(len(basis6) == 6, "D5: exact basis of the 6-dim (Lambda^4 H*)^A5")
B6 = cols_to_mat(basis6, 70)
ker0 = nullspace(DW * B6)
ok(len(ker0) == 2, "D6: W (equivalently J) acts on (Lambda^4 H*)^A5 with a 2-dim kernel: the weight-0 plane Pi_0")
PI0 = [flat(B6 * cols_to_mat([c], 6)) for c in ker0]
ok(cols_to_mat(PI0 + [OW[0], O3[0], O3[1]], 70).rank() == 2,
   "D7: w_W^2, Re Omega_f3, Im Omega_f3 all lie in Pi_0 (so Omega_f3, Omega_f4 in Pi_0 (x) Q(sqrt5)); w_W^2 is a "
   "rational combination of Re and Im Omega_f3")
DW2 = DW * DW
mult = {}
for lam in (0, -60, -240):
    Mlam = DW2 * B6 - lam * B6
    mult[lam] = 6 - Mlam.rank()
print("    multiplicities of W^2 eigenvalues 0, -60, -240 on (Lambda^4 H*)^A5:", mult)
ok(mult == {0: 2, -60: 2, -240: 2},
   "D9: W^2 has eigenvalues 0, -60, -240 (twice each) on the 6-dim space: J-weights 0, 0, +-2, +-4, as for "
   "(Lambda^4 H)^SO(4)_V = (S_22 V)^SO(4) (x) det^2 W + Lambda^4 V (x) Sym^4 W")
print(f"[{time.time() - T0:.1f}s] Part D done")

# ============================================================================ Part E: stabilisers in so(H)
SOH = []
for i, j in itertools.combinations(range(8), 2):
    E = zmat(8, 8)
    E[i, j], E[j, i] = 1, -1
    SOH.append(Gi * E)
D4 = [deriv(X, 4) for X in SOH]
ok(len(SOH) == 28 and cols_to_mat([flat(X) for X in SOH], 64).rank() == 28, "E1: so(H) has the exact basis G^-1 E_ij")


def stab_q(v):
    """rational stabiliser basis (8x8 fmpq_mat) of a rational 4-form v."""
    col = cols_to_mat([v], 70)
    L = cols_to_mat([flat(D * col) for D in D4], 70)
    out = []
    for c in nullspace(L):
        X = zmat(8, 8)
        for m, x in enumerate(c):
            if x != 0:
                X += SOH[m] * x
        out.append(X)
    return out


def stab_dim_k(O):
    A, B = O
    ca, cb = cols_to_mat([A], 70), cols_to_mat([B], 70)
    return 28 - krank_ab([(flat(D * ca), flat(D * cb)) for D in D4])


def sa_commutant_dim(S):
    """dim {Y : [Y, s] = 0 for s in S, G Y symmetric}; = 1 iff S acts irreducibly on H."""
    rows = []
    for s in S:
        for i in range(8):
            for j in range(8):
                r = [Z0] * 64
                for k in range(8):
                    r[8 * i + k] += s[k, j]
                    r[8 * k + j] -= s[i, k]
                rows.append(r)
    for i in range(8):
        for j in range(i + 1, 8):
            r = [Z0] * 64
            for k in range(8):
                r[8 * k + j] += G[i, k]
                r[8 * k + i] -= G[j, k]
            rows.append(r)
    M = fmpq_mat(len(rows), 64, [x for r in rows for x in r])
    return 64 - M.rank()


def is_ideal(S, MM):
    """is span_Q(sqrt5)(MM) an ideal of the rational algebra S? ([s, x] in span for all s, x)."""
    base = [(flat(A), flat(B)) for A, B in MM]
    for s in S:
        for A, B in MM:
            c = (flat(s * A - A * s), flat(s * B - B * s))
            if krank_ab(base + [c]) > 3:
                return False
    return True


def has_W(S):
    return cols_to_mat([flat(X) for X in S] + [flat(MW)], 64).rank() == len(S)


TAB = []
for idx in nz:
    S = stab_q(RV[idx])
    d = len(S)
    irr = sa_commutant_dim(S) == 1
    i3, i4 = is_ideal(S, M3), is_ideal(S, M4)
    TAB.append((idx, d, irr, has_W(S), i3, i4))
    ok(i3 == i4, f"E2[orbit {idx}]: f3 is an ideal of the stabiliser iff f4 is (rational form, Galois-stable stabiliser)")
dims = sorted({t[1] for t in TAB})
print("    native orbit-form stabilisers: dim -> count:", {d: sum(1 for t in TAB if t[1] == d) for d in dims})
print("    (dim, irreducible, contains W, f3 ideal, f4 ideal) -> count:",
      {k: sum(1 for t in TAB if t[1:] == k) for k in sorted({t[1:] for t in TAB})})
ok(all(t[1] >= 6 for t in TAB), "E3: every native stabiliser contains so(4)_V (dim >= 6; B1)")
ok({t[1:] for t in TAB} == {(6, False, False, True, True), (16, True, True, False, False)},
   "E3a: exactly two stabiliser types occur among the 94 nonzero native orbit forms on H: so(4)_V (reducible) and a "
   "16-dim irreducible one containing W")
ok(all(cols_to_mat([RV[t[0]], OW[0]], 70).rank() == 1 for t in TAB if t[1] == 16) and
   cols_to_mat([RV[t[0]] for t in TAB if t[1] == 6] + [OW[0]], 70).rank() == 6,
   "E3b: the orbit forms with the 16-dim stabiliser restrict to nonzero multiples of w_W^2 (so it is u(4)_J); the "
   "so(4)_V-type ones span the whole 6-dim space")
NIRR = [t for t in TAB if t[2]]
print(f"    native orbit forms with an irreducible stabiliser: {len(NIRR)}")

SW = stab_q(OW[0])
ok(len(SW) == 16 and sa_commutant_dim(SW) == 1 and has_W(SW),
   "E4: stab(w_W^2) has dim 16 (= u(4)_J), contains W and acts irreducibly on H")
ok(not is_ideal(SW, M3) and not is_ideal(SW, M4), "E5: neither f3 nor f4 is an ideal of stab(w_W^2) = u(4)_J")
d3 = stab_dim_k(O3)
ok(d3 == 13 and stab_dim_k(O4) == 13, "E6: stab(Omega_f3) and stab(Omega_f4) have dim 13 (= sp(1) + sp(2)) over Q(sqrt5)")
# the 13-dim algebra f3 + z(f3): z(f3) = f4 + RW + f4 . Sym0End_A5(H) ; build End_A5(H) and its symmetric part


def comm_eqs(R):
    """64 x 64 matrix of Y -> Y R - R Y; row (i,l), column (a,b): R[b,l] [a = i] - R[i,a] [b = l]."""
    M = zmat(64, 64)
    for i in range(8):
        for l in range(8):
            for a in range(8):
                for b in range(8):
                    v = (R[b, l] if a == i else 0) - (R[i, a] if b == l else 0)
                    if v != 0:
                        M[8 * i + l, 8 * a + b] = v
    return M


EA5 = nullspace(stack([comm_eqs(R) for R in RG]))
EAM = [fmpq_mat(8, 8, v) for v in EA5]
ok(len(EAM) == 4 and all(Y * R == R * Y for Y in EAM for R in RG), "E7: End_A5(H) has dimension 4 (= M_2(R)), exact")
SYM0 = [Y for Y in (nullspace(stack([cols_to_mat([flat((G * Y).transpose() - G * Y) for Y in EAM], 64),
                                     cols_to_mat([flat(Y * MW + MW * Y) for Y in EAM], 64)])))]
SYM0 = [sum((EAM[m] * x for m, x in enumerate(c) if x != 0), zmat(8, 8)) for c in SYM0]
ok(len(SYM0) == 2, "E8: the self-adjoint elements of End_A5(H) anticommuting with W form a 2-dim space (Sym^2_0 of R^2)")
Z3 = [(A, B) for A, B in M4] + [(MW, zmat(8, 8))] + [(A * Y, B * Y) for A, B in M4 for Y in SYM0]
Z4 = [(A, B) for A, B in M3] + [(MW, zmat(8, 8))] + [(A * Y, B * Y) for A, B in M3 for Y in SYM0]


def skew(x):
    return all((G * P).transpose() == -(G * P) for P in x)


ok(all(skew(x) for x in Z3 + Z4) and krank_ab([(flat(A), flat(B)) for A, B in M3 + Z3]) == 13,
   "E9a: the 13 elements f3 + f4 + RW + f4.Sym0(End_A5 H) lie in so(H) and are independent over Q(sqrt5)")
ok(krank_ab([(flat(A), flat(B)) for A, B in Z3]) == 10 and
   all(is0(kmul(x, y)[0] - kmul(y, x)[0]) and is0(kmul(x, y)[1] - kmul(y, x)[1]) for x in M3 for y in Z3),
   "E9: z(f3) contains the 10 independent elements f4 + RW + f4.Sym0(End_A5 H) (= sp(2)), all commuting with f3")


def kills(O, X):
    A, B = O
    XA, XB = X
    ca, cb = cols_to_mat([A], 70), cols_to_mat([B], 70)
    DA, DB = deriv(XA, 4), deriv(XB, 4)
    return is0(DA * ca + 5 * (DB * cb)) and is0(DA * cb + DB * ca)


ok(all(kills(O3, x) for x in M3 + Z3), "E10: f3 + z(f3) (13 elements) kills Omega_f3, so stab(Omega_f3) = f3 + sp(2)_f3 "
                                       "(dimension E6): f3 is its sp(1) ideal")
ok(any(not (krank_ab([(flat(A), flat(B)) for A, B in M4] +
                     [(flat(kmul(z, x)[0] - kmul(x, z)[0]), flat(kmul(z, x)[1] - kmul(x, z)[1]))]) == 3)
       for z in Z3 for x in M4),
   "E11: f4 is not an ideal of stab(Omega_f3) (some element of sp(2)_f3 moves f4 out of f4); by conjugation f3 is not "
   "an ideal of stab(Omega_f4)")
ok(all(kills(O4, x) for x in M4 + Z4), "E10b: f4 + z(f4) (13 elements) kills Omega_f4 (the conjugate statement)")
# ---- the weight-0 plane Pi_0 = <A0, B0>, Omega_f3 = A0 + sqrt5 B0 (rational A0, B0)
A0, B0 = O3
KK = SO4V + [MW]
ok(cols_to_mat([flat(X) for X in KK], 64).rank() == 7 and sa_commutant_dim(KK) == 1,
   "E12: k := so(4)_V + RW = f3 + f4 + RW (dim 7) acts IRREDUCIBLY on H (self-adjoint commutant = R), although "
   "so(4)_V alone does not (H = V + V)")
ok(sa_commutant_dim(SO4V) == 3, "E13: so(4)_V alone: self-adjoint commutant of dim 3 (Sym^2 R^2): reducible, H = V + V")
ok(all(is0(D * cols_to_mat([A0], 70)) and is0(D * cols_to_mat([B0], 70)) for D in [deriv(X, 4) for X in KK]),
   "E14: k kills Pi_0 pointwise, so every nonzero form in Pi_0 has an irreducible stabiliser containing f3 + f4 + RW")
X9 = None
for X in SW:
    if cols_to_mat([flat(Y) for Y in KK] + [flat(X)], 64).rank() == 8:
        X9 = (X, zmat(8, 8))
        break
XR = (M4[0][0] * SYM0[0], M4[0][1] * SYM0[0])          # in z(f3), J-antilinear: the 6_R piece
XL = (M3[0][0] * SYM0[0], M3[0][1] * SYM0[0])          # in z(f4), J-antilinear: the 6_L piece
ok(X9 is not None and krank_ab([(flat(A), flat(B)) for A, B in [(Y, zmat(8, 8)) for Y in KK] + [X9, XR, XL]]) == 10,
   "E15: representatives X9 in u(4)_J - k, XR in z(f3) - k, XL in z(f4) - k, independent mod k")


def ray_cond(X):
    """the pair (X.A0, X.B0) over Q(sqrt5): X kills x A0 + y B0 iff x X.A0 + y X.B0 = 0."""
    XA, XB = X
    DA, DB = deriv(XA, 4), deriv(XB, 4)
    out = []
    for v in (A0, B0):
        c = cols_to_mat([v], 70)
        out.append((flat(DA * c), flat(DB * c)))
    return out


RAYS = {}
for nm, X, target in (("9 = u(4)_J/k", X9, OW), ("6_R = z(f3)/k", XR, O3), ("6_L = z(f4)/k", XL, O4)):
    pair = ray_cond(X)
    r = krank_ab(pair)
    RAYS[nm] = r
    ok(r == 1 and kills(target, X),
       f"E16[{nm}]: on Pi_0 the piece {nm} kills exactly one ray (rank 1 condition), and that ray is the named form")
print(f"[{time.time() - T0:.1f}s] Part E done")

# ============================================================================ Part F: the odd block iota3 x Lambda^3 H of 4-forms on C
FI, Pi3 = cc["FI"], cc["Pi3"]
ZQ5 = cc["Q5"](0)


def chi_of(P, p, m):
    q = list(range(20))
    for _ in range(m):
        q = [p[i] for i in q]
    return sum((P.entry(k, q[k]) for k in range(20)), ZQ5)


Q5c = cc["Q5"]
from fractions import Fraction as _Fr  # noqa: E402
dI3H = sum(((chi_of(Pi3, p, 1)) * ((chi_of(Ph, p, 1) ** 3 - Q5c(3) * chi_of(Ph, p, 1) * chi_of(Ph, p, 2)
                                     + Q5c(2) * chi_of(Ph, p, 3)) * Q5c(_Fr(1, 6))) for p in FPERM), ZQ5) * Q5c(_Fr(1, 60))
print(f"    dim (iota3 x Lambda^3 H)^A5 = {dI3H}")
ok(dI3H == Q5c(2), "F1: dim (iota3 (x) Lambda^3 H*)^A5 = 2 (exact characters over the 60 rotations)")
dI = lcm(*[int(c.A[i, 0].q) for c in FI for i in range(20)] + [int(c.B[i, 0].q) for c in FI for i in range(20)])
IA = [[int((c.A[r, 0] * dI).p) for r in range(20)] for c in FI]
IB = [[int((c.B[r, 0] * dI).p) for r in range(20)] for c in FI]
T3 = SUB[3]


def m3(rows, cols):
    r1, r2, r3 = rows
    c1, c2, c3 = cols
    return (BI[r1][c1] * M2[(r2, r3)][CPI[(c2, c3)]] - BI[r1][c2] * M2[(r2, r3)][CPI[(c1, c3)]]
            + BI[r1][c3] * M2[(r2, r3)][CPI[(c1, c2)]])


M3R = {tr: [m3(tr, cl) for cl in T3] for tr in itertools.combinations(range(20), 3)}


def odd_block(quad):
    """T(iota_i, h_j, h_k, h_l) for the oriented quad, (A, B) int parts, 3 x 56 flattened."""
    outA, outB = [0] * 168, [0] * 168
    for t in range(4):
        rest = quad[:t] + quad[t + 1:]
        mr = M3R[rest]
        sg = -1 if t % 2 else 1
        r = quad[t]
        for i in range(3):
            a, b = sg * IA[i][r], sg * IB[i][r]
            if a == 0 and b == 0:
                continue
            base = 56 * i
            for n in range(56):
                x = mr[n]
                if x:
                    outA[base + n] += a * x
                    outB[base + n] += b * x
    return outA, outB


OB = {quad: odd_block(quad) for quad in itertools.combinations(range(20), 4)}
ODD = []
for o in NE:
    va, vb = [0] * 168, [0] * 168
    for srt, sg in o["terms"].items():
        a, b = OB[srt]
        for n in range(168):
            va[n] += sg * a[n]
            vb[n] += sg * b[n]
    ODD.append(([fmpq(x) for x in va], [fmpq(x) for x in vb]))
rkO = krank_ab(ODD)
nzO = sum(1 for va, vb in ODD if any(x != 0 for x in va + vb))
print(f"    native orbit 4-forms with a nonzero iota3 x Lambda^3 H part on C: {nzO}; rank of that part = {rkO}")
ok(rkO == 2, "F2: the native orbit 4-forms restrict ONTO the 2-dim odd block (iota3 (x) Lambda^3 H*)^A5 (exact rank 2)")
# non-preservation: f3 and f4 act on H only, as 1 (x) D^3(X) on iota3 (x) Lambda^3 H
DX = {nm: [(deriv(A, 3), deriv(B, 3)) for A, B in MM] for nm, MM in (("f3", M3), ("f4", M4))}


def moved(v, Ds):
    va, vb = v
    for DA, DB in Ds:
        for i in range(3):
            ca = cols_to_mat([va[56 * i:56 * i + 56]], 56)
            cb = cols_to_mat([vb[56 * i:56 * i + 56]], 56)
            if not (is0(DA * ca + 5 * (DB * cb)) and is0(DA * cb + DB * ca)):
                return True
    return False


ok(all(moved(v, DX["f3"]) and moved(v, DX["f4"]) for v in ODD if any(x != 0 for x in v[0] + v[1])),
   "F3: f3 and f4 move every native 4-form whose odd part on C is nonzero (exact)")
inv3 = {nm: 56 - stack([DA for DA, _ in Ds] + [DB for _, DB in Ds]).rank() for nm, Ds in DX.items()}
ok(inv3 == {"f3": 0, "f4": 0}, "F4: (Lambda^3 H*)^f3 = (Lambda^3 H*)^f4 = 0 (exact): -1 in each SU(2) acts on H as -1")
# f1 and the diagonal f13 = mu3 f1 + mu1 f3 are block diagonal on C = iota3 + H: (X.T)_i = -sum_m Mi[m,i] T_m + D3(X_H) T_i
KMc, kinv = cc["KM"], cc["kinv"]
BI3 = KMc(fmpq_mat(20, 3, [FI[j].A[i, 0] for i in range(20) for j in range(3)]),
          fmpq_mat(20, 3, [FI[j].B[i, 0] for i in range(20) for j in range(3)]))
GI3i = kinv(BI3.T() * BI3)


def block_coords(X):
    Mi = GI3i * BI3.T() * X * BI3
    ok((BI3 * Mi - X * BI3).zero(), "F5: the operator preserves iota3; exact coordinates")
    MH = (cq(X.A), cq(X.B))
    return (Mi.A, Mi.B), (deriv(MH[0], 3), deriv(MH[1], 3))


def moved_block(v, Xs):
    va, vb = v
    T = [(cols_to_mat([va[56 * i:56 * i + 56]], 56), cols_to_mat([vb[56 * i:56 * i + 56]], 56)) for i in range(3)]
    for (MA, MB), (DA, DB) in Xs:
        for i in range(3):
            ra = DA * T[i][0] + 5 * (DB * T[i][1])
            rb = DA * T[i][1] + DB * T[i][0]
            for m in range(3):
                a, b = MA[m, i], MB[m, i]
                ra = ra - (T[m][0] * a + T[m][1] * (5 * b))
                rb = rb - (T[m][1] * a + T[m][0] * b)
            if not (is0(ra) and is0(rb)):
                return True
    return False


BLK = {"f1": [block_coords(X) for X in cc["F1"]], "f13": [block_coords(X) for X in cc["FD"]],
       "f3": [block_coords(X) for X in F3], "f4": [block_coords(X) for X in F4]}
# positive control of the block derivation (signs of the iota3 and H parts): native 3-forms, block iota3 x Lambda^2 H
ORB3, seen3 = [], set()
for tri in itertools.combinations(range(20), 3):
    if tri in seen3:
        continue
    terms = {}
    for p in FPERM:
        img = [p[x] for x in tri]
        srt = tuple(sorted(img))
        terms[srt] = inv_sign(img)
        seen3.add(srt)
    ORB3.append(terms)
ok(len(ORB3) == 21, "F7: the 21 A5-orbit 3-forms on face triples (chained basis of native 3-forms)")


def mixed3(tri):
    outA, outB = [0] * 84, [0] * 84
    for t in range(3):
        rest = tri[:t] + tri[t + 1:]
        m2 = M2[rest]
        sg = -1 if t % 2 else 1
        for i in range(3):
            a, b = sg * IA[i][tri[t]], sg * IB[i][tri[t]]
            for n, cp in enumerate(SUB[2]):
                x = m2[CPI[cp]]
                if x:
                    outA[28 * i + n] += a * x
                    outB[28 * i + n] += b * x
    return outA, outB


MX = {tri: mixed3(tri) for tri in itertools.combinations(range(20), 3)}
MIX = []
for terms in ORB3:
    va, vb = [0] * 84, [0] * 84
    for srt, sg in terms.items():
        a, b = MX[srt]
        for n in range(84):
            va[n] += sg * a[n]
            vb[n] += sg * b[n]
    MIX.append(([fmpq(x) for x in va], [fmpq(x) for x in vb]))


def moved_gen(v, Xs, nb):
    va, vb = v
    T = [(cols_to_mat([va[nb * i:nb * i + nb]], nb), cols_to_mat([vb[nb * i:nb * i + nb]], nb)) for i in range(3)]
    for (MA, MB), (DA, DB) in Xs:
        for i in range(3):
            ra = DA * T[i][0] + 5 * (DB * T[i][1])
            rb = DA * T[i][1] + DB * T[i][0]
            for m in range(3):
                a, b = MA[m, i], MB[m, i]
                ra = ra - (T[m][0] * a + T[m][1] * (5 * b))
                rb = rb - (T[m][1] * a + T[m][0] * b)
            if not (is0(ra) and is0(rb)):
                return True
    return False


BLK2 = {nm: [(Mi, (deriv(cq(X.A), 2), deriv(cq(X.B), 2))) for Mi, X in zip([b[0] for b in BLK[nm]], L)]
        for nm, L in (("f1", cc["F1"]), ("f13", cc["FD"]))}
nzm = [v for v in MIX if any(x != 0 for x in v[0] + v[1])]
ok(len(nzm) == 21 and krank_ab(MIX) == 3,
   "F8: all 21 native 3-forms have a nonzero iota3 x Lambda^2 H part on C, of rank 3 (= chained B1/C3)")
ok(not any(moved_gen(v, BLK2["f13"], 28) for v in MIX) and any(moved_gen(v, BLK2["f1"], 28) for v in MIX),
   "F9 (control): the same block derivation reproduces the chained 3-form result: the diagonal f13 kills the mixed "
   "part of every native 3-form, f1 does not (sign conventions of the iota3 and H parts confirmed)")
ok(all(moved_block(v, BLK[nm]) for nm in BLK for v in ODD),
   "F6: each of the four candidates f1, f3, f4 and the diagonal f13 moves EVERY native orbit 4-form on C (its odd part "
   "iota3 x Lambda^3 H is nonzero and is moved): '(N4) preserves the native 4-forms on C' selects none of them")
print(f"[{time.time() - T0:.1f}s] Part F done")

print(f"PASS s4.su2_4forms_hidden8: {len(CHECKS)} named checks ({len(set(CHECKS))} distinct), {time.time() - T0:.1f}s")
print("  exact: (Lambda^k H*)^A5 = (Lambda^k H*)^{f3+f4} for every k; Poincare 1 + t^2 + 6t^4 + t^6 + t^8;")
print(f"  exact: {len(NE)} native orbit 4-forms on R^20 restrict ONTO the 6-dim (Lambda^4 H*)^A5;")
print("  exact: Omega_f3 (stab f3 + sp(2), dim 13) is a Q(sqrt5)-combination of native forms but not a multiple of a")
print("         rational one; for every native orbit form, f3 is an ideal of its stabiliser iff f4 is;")
print(f"  exact: native stabilisers on H: so(4)_V (reducible) x {sum(1 for t in TAB if t[1] == 6)}, u(4)_J (irreducible, "
      f"no su(2) ideal) x {sum(1 for t in TAB if t[1] == 16)}; weight-0 plane: k = f3+f4+RW off three rays;")
print("  exact: on C = iota3 + H every native 4-form has a nonzero iota3 x Lambda^3 H part (rank 2) moved by f1, f3, f4")
print("         and the diagonal f13: '(N4) preserves the native 4-forms on C' selects none (control: (N3) gives f13).")
