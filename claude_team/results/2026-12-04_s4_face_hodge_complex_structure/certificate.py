#!/usr/bin/env python3
"""Certificate for s4.face_hodge_complex_structure (P4.3; native set: the Q101 face Hodge operator W).

Native objects, rebuilt exactly with cathedral_engine.geometry (vertices in Q(sqrt5), 20 faces, the 120 elements of I_h):
  * W[i,j] = sign( sum_{k in f_i & f_j} v_k . (c_i x c_j) ),  c_f = sum_{k in f} v_k
    (the Q101 definition, research_archive/2026-11-14_q101_moving_arf/MOVING_ARF_DERIVATION.py; J = W/sqrt15 is the
    complex structure DECLARED in Q161da, research_archive/2026-11-21_q161_hidden_complex_chiral_bridge/);
  * O1_k, O2_k: for each vertex k, the oriented pentagon (edge-adjacent face pairs) and pentagram (vertex-only face
    pairs) circulations on the five faces around k, with the same sign rule sign(v_k . (c_i x c_j));
  * Ph = I - C (C^T C)^-1 C^T (rank 8, the hidden 4_3 + 4_5), P3 = Ph(5 - L)/2, P5 = Ph(L - 3)/2 (engine, exact).

Coordinates on the hidden 8: B = 8 pivot columns of Ph, Gm = B^T B. Every operator supported on the hidden 8 is
X = B m B^T for a unique 8x8 m (m = Gm^-1 B^T X B Gm^-1); X is antisymmetric iff m is; X Y <-> m Gm n;
Pi_g X Pi_g^T <-> r_g m r_g^T with r_g = Gm^-1 B^T Pi_g B; tr(X Y) = tr(m Gm n Gm). For X not supported on the
hidden 8 the same formula gives the compression Ph X Ph.

Exactness: every matrix identity is checked exactly over Q (python-flint fmpq_mat); the orientation signs are exact
signs of elements of Q(sqrt5) (cathedral_engine.fields.Q5). The 3 / 3' split, which is not defined over Q, is handled
by two exact rational identities for the central element z = sum_{5A} g - sum_{5B} g (z = +-4 sqrt5 on 3 / 3')
and the Galois argument stated in RESULT.md. Nothing is floating point.
"""
import sys
import time
from fractions import Fraction as Fr
from itertools import combinations
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))
from cathedral_engine import geometry as G  # noqa: E402
from cathedral_engine.fields import Q5  # noqa: E402
from flint import fmpq, fmpq_mat  # noqa: E402

CHECKS = []


def ok(cond, msg):
    if not cond:
        raise SystemExit("FAIL: " + msg)
    CHECKS.append(msg)


# ------------------------------------------------------------------------------------------ exact helpers
def q(x):
    x = Fr(x)
    return fmpq(x.numerator, x.denominator)


def Mat(rows):
    rows = [list(r) for r in rows]
    return fmpq_mat(len(rows), len(rows[0]), [q(x) for r in rows for x in r])


def eye(n):
    return fmpq_mat(n, n, [1 if i == j else 0 for i in range(n) for j in range(n)])


def zmat(n, m):
    return fmpq_mat(n, m)


def is_zero(A):
    return all(x == 0 for x in A.entries())


def tr(A):
    return sum((A[i, i] for i in range(A.nrows())), fmpq(0))


def pivots(A):
    R, r = A.rref()
    out = []
    for i in range(r):
        out.append(next(j for j in range(A.ncols()) if R[i, j] != 0))
    return out


def nullspace(A):
    """Exact basis (list of python lists of fmpq) of the right kernel of an fmpq_mat."""
    N, _ = A.numer_denom()
    K, nul = N.nullspace()
    return [[fmpq(int(K[i, j])) for i in range(K.nrows())] for j in range(nul)]


def rows_rank(vectors):
    if not vectors:
        return 0
    return fmpq_mat(len(vectors), len(vectors[0]), [x for v in vectors for x in v]).rank()


# ------------------------------------------------------------------------------------------- geometry
def build():
    V = G.vertices("icosahedron")
    ico = G.icosahedron()
    Fs = ico["faces"]
    nF = len(Fs)

    def add(a, b):
        return tuple(x + y for x, y in zip(a, b))

    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]

    def cross(a, b):
        return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])

    cent = [add(add(V[f[0]], V[f[1]]), V[f[2]]) for f in Fs]
    Wl = [[0] * nF for _ in range(nF)]
    O1 = [[[0] * nF for _ in range(nF)] for _ in range(12)]
    O2 = [[[0] * nF for _ in range(nF)] for _ in range(12)]
    edge_pairs = vertex_pairs = 0
    for i in range(nF):
        for j in range(nF):
            if i == j:
                continue
            common = set(Fs[i]) & set(Fs[j])
            if not common:
                continue
            n = cross(cent[i], cent[j])
            tot = Q5(0)
            for k in common:
                y = dot(V[k], n)
                tot = tot + y
                ok(not y.is_zero(), f"G0: orientation of faces {i},{j} about vertex {k} is nonzero")
                (O1 if len(common) == 2 else O2)[k][i][j] = y.sign()
            Wl[i][j] = 0 if tot.is_zero() else tot.sign()
            if len(common) == 2:
                edge_pairs += 1
            else:
                vertex_pairs += 1
    return V, ico, Fs, Wl, O1, O2, edge_pairs, vertex_pairs


def main() -> int:
    t0 = time.time()
    V, ico, Fs, Wl, O1, O2, n_edge, n_vert = build()
    nF = 20
    ok(n_edge == 60 and n_vert == 120, "20 faces: 30 edge-adjacent and 60 vertex-only unordered face pairs")

    # ---------------------------------------------------------------- A. W exactly, and its pentagram form
    W, Ph, P3, P5 = Mat(Wl), Mat(ico["Ph"]), Mat(ico["P3"]), Mat(ico["P5"])
    L = Mat(ico["L_face"])
    ok(is_zero(W.transpose() + W), "A1: W^T = -W")
    ok(is_zero(W * W + Ph * 15), "A2: W^2 = -15 Ph (Q101 identity)")
    ok(is_zero(L * W + W * L - W * 8), "A3: L W + W L = 8 W (Q101 identity)")
    ok(is_zero(P3 * W - W * P5) and is_zero(P5 * W - W * P3), "A4: P3 W = W P5 and P5 W = W P3 (W swaps 4_3 and 4_5)")
    ok(is_zero(Ph * W - W) and is_zero(W * Ph - W), "A5: W = Ph W Ph (W lives on the hidden 8)")
    for i in range(nF):
        nz = [j for j in range(nF) if Wl[i][j]]
        ok(len(nz) == 6 and all(len(set(Fs[i]) & set(Fs[j])) == 1 for j in nz),
           f"A6: row {i} of W has exactly 6 nonzero entries, all at vertex-only neighbours")
    for i in range(nF):
        for j in range(nF):
            if len(set(Fs[i]) & set(Fs[j])) == 2:
                ok(Wl[i][j] == 0, "A7: edge-adjacent face pairs carry W = 0 (the two vertex terms cancel)")
    S1 = [[sum(O1[k][i][j] for k in range(12)) for j in range(nF)] for i in range(nF)]
    S2 = [[sum(O2[k][i][j] for k in range(12)) for j in range(nF)] for i in range(nF)]
    ok(all(x == 0 for r in S1 for x in r), "A8: sum_k O1_k = 0 (pentagon circulations cancel on every edge)")
    ok(S2 == Wl, "A9: W = sum_k O2_k, the sum of the 12 oriented vertex pentagrams")
    for k in range(12):
        for Ok in (O1[k], O2[k]):
            rows = [i for i in range(nF) if any(Ok[i])]
            ok(len(rows) == 5 and all(sorted(Ok[i][j] for j in range(nF) if Ok[i][j]) == [-1, 1] for i in rows),
               f"A10: O1_{k}, O2_{k} are oriented 5-cycles on the five faces around vertex {k}")

    # ---------------------------------------------------------------- B. symmetry of W under I_h
    fidx = {frozenset(f): i for i, f in enumerate(Fs)}
    syms = G.ih_symmetries()
    rots, imps = [], []
    inversion = None
    for g, R, s in syms:
        fp = [fidx[frozenset(g[v] for v in f)] for f in Fs]
        good_W = all(Wl[fp[i]][fp[j]] == s * Wl[i][j] for i in range(nF) for j in range(nF))
        good_O = all(O[g[k]][fp[i]][fp[j]] == s * O[k][i][j]
                     for O in (O1, O2) for k in range(12) for i in range(nF) for j in range(nF) if O[k][i][j])
        ok(good_W and good_O, "B1: Pi_g W Pi_g^T = det(g) W and Pi_g O_k Pi_g^T = det(g) O_(g k), all 120 g")
        (rots if s > 0 else imps).append((g, R, fp))
        if all(R[a][b] == (-1 if a == b else 0) for a in range(3) for b in range(3)):
            inversion = fp
    ok(len(rots) == 60 and len(imps) == 60 and inversion is not None,
       "B2: 60 rotations commute with W, 60 improper elements (incl. the inversion) anticommute with W")

    # ---------------------------------------------------------------- C. hidden coordinates and the commutant
    piv = pivots(Ph)
    ok(len(piv) == 8, "C0: rank Ph = 8")
    B = Mat([[ico["Ph"][i][j] for j in piv] for i in range(nF)])
    Bt = B.transpose()
    Gm = Bt * B
    Gi = Gm.inv()

    def coords(X):
        return Gi * Bt * X * B * Gi

    def pmat(fp):
        A = zmat(nF, nF)
        for f in range(nF):
            A[fp[f], f] = 1
        return A

    ok(is_zero(B * coords(Ph) * Bt - Ph) and is_zero(B * coords(W) * Bt - W), "C1: X = B m B^T reproduces Ph and W")
    rg_rot, rg_imp = [], []
    for lst, out in ((rots, rg_rot), (imps, rg_imp)):
        for g, R, fp in lst:
            Pg = pmat(fp)
            r = Gi * Bt * Pg * B
            ok(is_zero(Pg * B - B * r), "C2: Pi_g B = B r_g (Pi_g preserves the hidden 8), all 120 g")
            out.append((g, R, r))

    def commutant_system(rlist, antisym):
        rows = []
        for _, _, r in rlist:
            for i in range(8):
                for j in range(8):
                    row = [r[i, k] * r[j, l] for k in range(8) for l in range(8)]
                    row[i * 8 + j] -= 1
                    rows.append(row)
        if antisym:
            for i in range(8):
                for j in range(i, 8):
                    row = [fmpq(0)] * 64
                    row[i * 8 + j] += 1
                    row[j * 8 + i] += 1
                    rows.append(row)
        return fmpq_mat(len(rows), 64, [x for r in rows for x in r])

    aW = coords(W)
    vW = [aW[i, j] for i in range(8) for j in range(8)]
    k_a5 = nullspace(commutant_system(rg_rot, False))
    k_a5_anti = nullspace(commutant_system(rg_rot, True))
    k_ih = nullspace(commutant_system(rg_rot + rg_imp, False))
    k_ih_anti = nullspace(commutant_system(rg_rot + rg_imp, True))
    ok(len(k_a5) == 4, "C3: End_A5(hidden 8) has dimension 4 (= M_2(R): hidden 8 = 4 + 4, the real 4 twice)")
    ok(len(k_a5_anti) == 1 and rows_rank(k_a5_anti + [vW]) == 1,
       "C4: the antisymmetric A5-commutant on the hidden 8 is exactly the line R W")
    ok(len(k_ih) == 2 and len(k_ih_anti) == 0,
       "C5: End_Ih(hidden 8) has dimension 2 (4_3, 4_5 of opposite parity) and contains no antisymmetric element")
    # Theorem 1 consequence: J A5-equivariant, J^T J = Ph, J^2 = -Ph  =>  J^T = -J  =>  J = lam W, 15 lam^2 = 1.
    ok(is_zero((W * W) * fmpq(-1, 15) - Ph) and is_zero(W.transpose() * W * fmpq(1, 15) - Ph),
       "C6: (W/sqrt15)^2 = -Ph and (W/sqrt15)^T (W/sqrt15) = Ph: J = +-W/sqrt15 are the only A5 orthogonal complex structures")
    # The whole commutant, explicitly: End_A5(hidden 8) = span{Ph, H, S, W} with H = P3 - P5, S = W H (split quaternions)
    H = P3 - P5
    S = W * H

    def v64(X):
        m = coords(X)
        return [m[i, j] for i in range(8) for j in range(8)]

    ok(rows_rank(k_a5 + [v64(Ph), v64(H), v64(S), v64(W)]) == 4 and rows_rank([v64(Ph), v64(H), v64(S), v64(W)]) == 4,
       "C7: End_A5(hidden 8) = span{Ph, H = P3 - P5, S = W H, W}, all native")
    ok(is_zero(H * H - Ph) and is_zero(S * S - Ph * 15) and is_zero(H * W + W * H) and is_zero(H * S + S * H)
       and is_zero(S * W + W * S) and is_zero(H.transpose() - H) and is_zero(S.transpose() - S),
       "C8: H^2 = Ph, S^2 = 15 Ph, W^2 = -15 Ph, H, S, W pairwise anticommute; H, S symmetric, W antisymmetric "
       "(so every A5 complex structure is a H + b S/sqrt15 + c W/sqrt15 with c^2 = 1 + a^2 + b^2; orthogonal iff a = b = 0)")
    ok(rows_rank(k_ih + [v64(P3), v64(P5)]) == 2,
       "C9: End_Ih(hidden 8) = span{P3, P5} = R + R: no Ih-equivariant complex structure exists, orthogonal or not")

    # ---------------------------------------------------------------- D. the centraliser u of J in so(hidden 8)
    ut = [(i, j) for i in range(8) for j in range(i + 1, 8)]

    def E(i, j):
        A = zmat(8, 8)
        A[i, j] = 1
        A[j, i] = -1
        return A

    def br(a, b):
        return a * Gm * b - b * Gm * a

    def vec(a):
        return [a[i, j] for i, j in ut]

    def from_vec(v):
        A = zmat(8, 8)
        for (i, j), x in zip(ut, v):
            A[i, j] = x
            A[j, i] = -x
        return A

    so_basis = [E(i, j) for i, j in ut]
    ok(all(is_zero(br(a, b).transpose() + br(a, b)) for a in so_basis[:6] for b in so_basis),
       "D0: the twisted bracket m Gm n - n Gm m preserves antisymmetry")
    adW = fmpq_mat(28, 28, [x for v in zip(*[vec(br(a, aW)) for a in so_basis]) for x in v])
    u_vecs = nullspace(adW)
    ok(len(u_vecs) == 16, "D1: the centraliser u of J in so(hidden 8) has dimension 16")
    U = [from_vec(v) for v in u_vecs]
    ok(rows_rank(u_vecs + [vec(aW)]) == 16, "D2: J lies in u")
    Umat = fmpq_mat(28, 16, [u_vecs[b][a] for a in range(28) for b in range(16)])
    Pinv = (Umat.transpose() * Umat).inv() * Umat.transpose()

    def ucoord(a):
        v = fmpq_mat(28, 1, vec(a))
        c = Pinv * v
        ok(is_zero(Umat * c - v), "D3: element lies in u")
        return [c[i, 0] for i in range(16)]

    C = [[ucoord(br(U[a], U[b])) for b in range(16)] for a in range(16)]

    def ubr(x, y):
        out = [fmpq(0)] * 16
        for a in range(16):
            if x[a] == 0:
                continue
            for b in range(16):
                if y[b] == 0:
                    continue
                f = x[a] * y[b]
                cab = C[a][b]
                out = [o + f * c for o, c in zip(out, cab)]
        return out

    centre = nullspace(fmpq_mat(16 * 16, 16, [C[a][b][c] for b in range(16) for c in range(16) for a in range(16)]))
    xW = ucoord(aW)
    ok(len(centre) == 1 and rows_rank(centre + [xW]) == 1, "D4: the centre of u is exactly R J")
    derived = [C[a][b] for a in range(16) for b in range(a + 1, 16)]
    ok(rows_rank(derived) == 15, "D5: [u, u] has dimension 15")
    K = fmpq_mat(16, 16, [-tr(U[a] * Gm * U[b] * Gm) for a in range(16) for b in range(16)])
    minors = [fmpq_mat(n, n, [K[i, j] for i in range(n) for j in range(n)]).det() for n in range(1, 17)]
    ok(all(m > 0 for m in minors), "D6: the trace form tr(XY) is negative definite on u (u is compact: u = u(4))")

    # A5 action on u, its character, isotypic projectors
    T5 = G.a5_character_table()
    rho = []
    for g, R, r in rg_rot:
        cols = [ucoord(r * Ua * r.transpose()) for Ua in U]
        rho.append((G.a5_class_of(R), fmpq_mat(16, 16, [cols[b][a] for a in range(16) for b in range(16)])))
    chi = {}
    for c, M in rho:
        chi.setdefault(c, set()).add(tr(M))
    ok(all(len(s) == 1 for s in chi.values()), "D7: the character of A5 on u is a class function")
    chi_u = {c: Fr(int(next(iter(s)).p), int(next(iter(s)).q)) for c, s in chi.items()}
    ok(chi_u == {"1": 16, "2": 0, "3": 1, "5A": 1, "5B": 1}, "D8: chi_u = (16, 0, 1, 1, 1) on (1, 2, 3, 5A, 5B)")
    ok(G.decompose_character(chi_u) == {"1": 1, "3": 1, "3'": 1, "4": 1, "5": 1},
       "D9: u = 1 + 3 + 3' + 4 + 5 as an A5-module (the registry typing of End(4)), multiplicity-free")
    # character of the whole so(hidden 8) as a cross-check
    chi_so = {}
    for g, R, r in rg_rot:
        t = sum((vec(r * Ea * r.transpose())[n] for n, Ea in enumerate(so_basis)), fmpq(0))
        chi_so.setdefault(G.a5_class_of(R), set()).add(t)
    chi_so = {c: Fr(int(next(iter(s)).p), int(next(iter(s)).q)) for c, s in chi_so.items()}
    ok(G.decompose_character(chi_so) == {"1": 1, "3": 3, "3'": 3, "4": 1, "5": 1},
       "D10: so(hidden 8) = 1 + 3.3 + 3.3' + 4 + 5")

    def char_val(c, x):
        v = T5["table"][c][x]
        return v

    def projector(irreps):
        d = {"1": 1, "3": 3, "3'": 3, "4": 4, "5": 5}
        P = zmat(16, 16)
        for c, M in rho:
            val = sum((char_val(c, x) * d[x] for x in irreps), Q5(0))
            ok(val.is_rational(), "D11: projector coefficient rational")
            P = P + M * q(val.a)
        return P * fmpq(1, 60)

    p1, pk, p4, p5 = projector(["1"]), projector(["3", "3'"]), projector(["4"]), projector(["5"])
    I16 = eye(16)
    ok(is_zero(p1 + pk + p4 + p5 - I16), "D12: p_1 + p_(3+3') + p_4 + p_5 = 1 on u")
    ok(all(is_zero(p * p - p) for p in (p1, pk, p4, p5)) and [p.rank() for p in (p1, pk, p4, p5)] == [1, 6, 4, 5],
       "D13: rational isotypic projectors of ranks 1, 6, 4, 5")
    z = zmat(16, 16)
    for c, M in rho:
        if c == "5A":
            z = z + M
        elif c == "5B":
            z = z - M
    ok(is_zero(z * z - pk * 80) and is_zero(z * pk - z) and is_zero(pk * z - z),
       "D14: z = sum_5A - sum_5B satisfies z^2 = 80 p_(3+3'), z = z p_(3+3') (z = +4 sqrt5 on 3, -4 sqrt5 on 3')")

    def colbasis(P):
        cols = [[P[i, j] for i in range(16)] for j in range(16)]
        out = []
        for v in cols:
            if rows_rank(out + [v]) > len(out):
                out.append(v)
        return out

    def apply(M, x):
        return [sum((M[i, j] * x[j] for j in range(16)), fmpq(0)) for i in range(16)]

    b1, bk, b4, b5 = colbasis(p1), colbasis(pk), colbasis(p4), colbasis(p5)
    ok(rows_rank(b1 + [xW]) == 1, "D15: the 1-component of u is R J")
    zero16 = [fmpq(0)] * 16
    ok(all(ubr(xW, y) == zero16 for y in b1 + bk + b4 + b5), "D16: J is central (exact)")
    ok(all(apply(p1, ubr(x, y)) == zero16 for x in bk + b4 + b5 for y in bk + b4 + b5),
       "D17: brackets never have a 1-component: [u, u] = 3 + 3' + 4 + 5")
    I1 = all(ubr(apply(z, x), y) == ubr(x, apply(z, y)) for x in bk for y in bk)
    I2 = all(apply(z, ubr(apply(z, x), y)) == [w * 80 for w in ubr(x, y)] for x in bk for y in bk)
    ok(I1, "D18 (I1): [z x, y] = [x, z y] on 3+3'  =>  [3, 3'] = 0")
    ok(I2, "D19 (I2): z [z x, y] = 80 [x, y] on 3+3'  =>  [3,3] in 3, [3',3'] in 3', 3+3' closed")

    def nonzero_witness(Pc, A, Bb):
        return any(any(w != 0 for w in apply(Pc, ubr(x, y))) for x in A for y in Bb)

    W1 = nonzero_witness(pk, b4, b4)
    W2 = nonzero_witness(pk, b5, b5)
    W3 = nonzero_witness(p5, bk, b4)
    W4 = nonzero_witness(p4, bk, b5)
    ok(W1 and W2 and W3 and W4, "D20: witnesses [4,4] in 3+3' != 0, [5,5] in 3+3' != 0, [3+3',4] has a 5-part, "
                                "[3+3',5] has a 4-part (exact rational nonzero entries)")

    # Bracket-support bounds; Galois: a rational nonzero element of 3+3' has nonzero 3- and 3'-parts, and the
    # 5-part of [3,4] vanishes iff that of [3',4] does (same for the 4-part of [3,5] / [3',5]).
    comps = ["1", "3", "3'", "4", "5"]
    full = {"3", "3'", "4", "5"}
    up = {}
    for a in comps:
        for b in comps:
            if "1" in (a, b):
                s = set()
            elif {a, b} == {"3"}:
                s = {"3"}
            elif {a, b} == {"3'"}:
                s = {"3'"}
            elif {a, b} == {"3", "3'"}:
                s = set()
            else:
                s = set(full)
            up[(a, b)] = s
    lo = {k: set() for k in up}
    for a in ("3", "3'"):
        lo[(a, "4")] |= {"5"}
        lo[("4", a)] |= {"5"}
        lo[(a, "5")] |= {"4"}
        lo[("5", a)] |= {"4"}
    lo[("4", "4")] |= {"3", "3'"}
    lo[("5", "5")] |= {"3", "3'"}
    dims = {"1": 1, "3": 3, "3'": 3, "4": 4, "5": 5}
    closed = []
    for n in range(6):
        for I in combinations(comps, n):
            S = set(I)
            sure_closed = all(up[(a, b)] <= S for a in S for b in S)
            sure_open = any(lo[(a, b)] - S for a in S for b in S)
            ok(sure_closed != sure_open, f"D21: subspace {sorted(S)} decided exactly once")
            if sure_closed:
                closed.append(tuple(sorted(S)))
    ok(len(closed) == 10, "D22: exactly 10 of the 32 A5-invariant subspaces of u are subalgebras")
    ok(sorted(closed) == sorted([tuple(sorted(x)) for x in [(), ("1",), ("3",), ("3'",), ("1", "3"), ("1", "3'"),
                                                            ("3", "3'"), ("1", "3", "3'"), ("3", "3'", "4", "5"),
                                                            ("1", "3", "3'", "4", "5")]]),
       "D23: they are 0, 1, 3, 3', 1+3, 1+3', 3+3', 1+3+3', su(4) = 3+3'+4+5, u")
    ok(not any(sum(dims[x] for x in S) in (8, 12) for S in closed),
       "D24: no A5-stable subalgebra of u has dimension 8 or 12: no su(3), no u(1)+su(2)+su(3), any typing")
    # closure of the colour-typed 3'+5 by the lower bounds: 3'+5 -> (+3 from [5,5]) -> (+4 from [3,5])
    S = {"3'", "5"}
    while True:
        add = set().union(*[lo[(a, b)] for a in S for b in S]) - S
        if not add:
            break
        S |= add
    ok(S == full, "D25: the Lie closure of the colour-typed 3'+5 in u is su(4) = [u,u] (likewise 3+5)")

    # exact rational Lie closures inside u
    def lie_dim(gens):
        basis = []
        for v in gens:
            if rows_rank(basis + [v]) > len(basis):
                basis.append(v)
        frontier = list(basis)
        while frontier:
            new = []
            for x in list(basis):
                for y in frontier:
                    w = ubr(x, y)
                    if rows_rank(basis + [w]) > len(basis):
                        basis.append(w)
                        new.append(w)
            frontier = new
        return len(basis)

    ok(lie_dim(b5) == 15, "D26: the Lie algebra generated by the 5 alone is su(4) (dim 15)")
    ok(lie_dim(bk) == 6, "D27: 3+3' = so(4) = su(2)+su(2) is a subalgebra (dim 6)")

    # ---------------------------------------------------------------- E. native face operators on the hidden 8
    a1 = [coords(Mat(O1[k])) for k in range(12)]
    a2 = [coords(Mat(O2[k])) for k in range(12)]
    ok(is_zero(sum(a2[1:], a2[0]) - aW), "E0: sum_k Ph O2_k Ph = W")

    def lie_so(gens):
        basis = []
        mats = []
        for g in gens:
            v = vec(g)
            if rows_rank(basis + [v]) > len(basis):
                basis.append(v)
                mats.append(g)
        frontier = list(mats)
        while frontier:
            new = []
            for x in list(mats):
                for y in frontier:
                    w = br(x, y)
                    v = vec(w)
                    if rows_rank(basis + [v]) > len(basis):
                        basis.append(v)
                        mats.append(w)
                        new.append(w)
            frontier = new
        return basis, mats

    def in_u(m):
        return is_zero(br(m, aW))

    span1 = rows_rank([vec(a) for a in a1])
    span2 = rows_rank([vec(a) for a in a2])
    commute1 = sum(1 for a in a1 if in_u(a))
    commute2 = sum(1 for a in a2 if in_u(a))
    L1, _ = lie_so(a1)
    L2, _ = lie_so(a2)
    L12, _ = lie_so(a1 + a2)
    ok((span1, span2) == (11, 12), "E1: the 12 compressed pentagons span 11 dims; the 12 compressed pentagrams span 12")
    ok(commute1 == 0 and commute2 == 0, "E2: no compressed pentagon or pentagram commutes with J")
    ok(len(L1) == 28 and len(L2) == 28 and len(L12) == 28,
       "E3: each family generates all of so(hidden 8) = so(8) (dim 28): the native face algebra is not J-linear")

    def jlin(m):
        return (m - aW * Gm * m * Gm * aW * fmpq(1, 15)) * fmpq(1, 2)

    p1v = [jlin(a) for a in a1]
    p2v = [jlin(a) for a in a2]
    ok(all(in_u(m) for m in p1v + p2v), "E4: the J-linear parts (X - J X J)/2 lie in u")
    Lp1, _ = lie_so(p1v)
    Lp2, _ = lie_so(p2v)
    Lpall, _ = lie_so(p1v + p2v + [aW])
    ok(rows_rank([vec(m) for m in p1v]) == 11 and len(Lp1) == 15,
       "E5: J-linear parts of the pentagons span 11 dims and generate a 15-dim subalgebra of u")
    ok(all(apply(p1, ucoord(from_vec(v))) == zero16 for v in Lp1),
       "E5b: it has no J-component, so it is [u,u] = su(4) (the only 15-dim subspace of u without the 1)")
    pent_coords = [ucoord(m) for m in p1v]
    ok(rows_rank([apply(p4, x) for x in pent_coords]) == 0 and rows_rank([apply(p1, x) for x in pent_coords]) == 0
       and rows_rank([apply(pk, x) for x in pent_coords]) == 6 and rows_rank([apply(p5, x) for x in pent_coords]) == 5,
       "E5c: the J-linear pentagon span is exactly 3+3'+5 (no 1, no 4); the 4 appears only in brackets")
    ok(len(Lp2) == 16 and len(Lpall) == 16,
       "E6: J-linear parts of the pentagrams (which contain J) generate all of u = u(4) (16)")

    # ---------------------------------------------------------------- F. tensor model hidden 8 = 4 (x) R^2 (for Cor. 5)
    aPh, aH, aS = coords(Ph), coords(H), coords(W * H)

    def to_m(x):
        out = zmat(8, 8)
        for a in range(16):
            if x[a] != 0:
                out = out + U[a] * x[a]
        return out

    def prod(m, n):
        return m * Gm * n

    ok(all(is_zero(prod(to_m(x), s) - prod(s, to_m(x))) for x in bk for s in (aH, aS)),
       "F1: 3+3' (the Lambda^2 4 (x) 1 part of u) commutes with H and S")
    ok(all(is_zero(prod(to_m(x), s) + prod(s, to_m(x))) for x in b1 + b4 + b5 for s in (aH, aS)),
       "F2: 1+4+5 (the Sym^2 4 (x) j part of u) anticommutes with H and S")
    rho_so = []
    for g, R, r in rg_rot:
        cols = [vec(r * Ea * r.transpose()) for Ea in so_basis]
        rho_so.append((G.a5_class_of(R), fmpq_mat(28, 28, [cols[b][a] for a in range(28) for b in range(28)])))

    def projector_so(irreps):
        d = {"1": 1, "3": 3, "3'": 3, "4": 4, "5": 5}
        P = zmat(28, 28)
        for c, M in rho_so:
            val = sum((char_val(c, x) * d[x] for x in irreps), Q5(0))
            P = P + M * q(val.a)
        return P * fmpq(1, 60)

    pso_k = projector_so(["3", "3'"])
    pso_rest = projector_so(["1", "4", "5"])
    ok(pso_k.rank() == 18 and pso_rest.rank() == 10 and is_zero(pso_k + pso_rest - eye(28)),
       "F3: so(hidden 8) = (3+3')-isotypic (dim 18) + (1+4+5)-isotypic (dim 10)")
    ks = [vec(prod(to_m(x), s)) for x in bk for s in (aPh, aH, aS)]
    ok(all(is_zero(prod(to_m(x), s).transpose() + prod(to_m(x), s)) for x in bk for s in (aPh, aH, aS))
       and rows_rank(ks) == 18
       and all(is_zero(pso_k * fmpq_mat(28, 1, v) - fmpq_mat(28, 1, v)) for v in ks),
       "F4: the (3+3')-isotypic part of so(hidden 8) is exactly (3+3').span{1, H, S}: multiplicity space span{1,H,S/sqrt15}")
    rest = [vec(to_m(x)) for x in b1 + b4 + b5]
    ok(rows_rank(rest) == 10 and all(is_zero(pso_rest * fmpq_mat(28, 1, v) - fmpq_mat(28, 1, v)) for v in rest),
       "F5: the 1-, 4- and 5-isotypic parts of so(hidden 8) lie in u (each occurs once)")
    ok(rows_rank([ubr(x, y) for x in bk for y in bk]) == 6,
       "F6: 3+3' is perfect, so with [3,3'] = 0 both 3 and 3' are non-abelian ([3',3'] = 3')")

    named = sorted({c.split(":")[0] for c in CHECKS})
    print(f"s4.face_hodge_complex_structure: {len(CHECKS)} assertions ({len(named)} named checks) passed "
          f"in {time.time() - t0:.1f} s")
    print("THEOREM 1 (exact): W is A5-invariant and Ih-odd, W^2 = -15 Ph, W swaps 4_3 <-> 4_5, W = sum of the 12 "
          "vertex pentagrams; the antisymmetric A5-commutant on the hidden 8 is R W, so J = +-W/sqrt15 are the ONLY "
          "A5-equivariant orthogonal complex structures there; no Ih-equivariant one exists.")
    print("CLASSIFICATION 2 (exact): u = centraliser of J in so(8) is 16-dim, centre R J, [u,u] 15-dim, compact, "
          "typed 1+3+3'+4+5; exactly 10 A5-invariant subalgebras (0,1,3,3',1+3,1+3',3+3',1+3+3',su(4),u); "
          "none of dimension 8 or 12; closure(3'+5) = su(4).")
    print("NATIVE GENERATION (exact): compressed pentagons / pentagrams each generate so(8); their J-linear parts "
          "generate su(4) and u(4) respectively.")
    print("COROLLARY 5 (proof from F1-F6, D10, D20): so(hidden 8) = 3'.span{1,H,S'} + ... contains NO A5-stable su(3) "
          "(an A5-stable su(3) must be s.3(') + 5; the 4-part of [A s, B] forces s traceless, then [3',3'] s^2 leaves it); "
          "hence no A5-stable u(1)+su(2)+su(3) either.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
