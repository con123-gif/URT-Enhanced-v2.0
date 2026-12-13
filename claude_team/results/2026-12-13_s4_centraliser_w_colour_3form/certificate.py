#!/usr/bin/env python3
"""Certificate for s4.centraliser_w_colour_3form (P4.3 / acceptance (c)): the centraliser of the native u(1) W inside
the generated algebra S = Lie{N_tau, W} = so(iota3) + so(E9 + O7), the A5-stable u(1)+su(2)+su(3) inside it, why no
centraliser principle can select one of them, and the A5-invariant 3-forms on the colour carrier K = 3' + 5.

Part Z  z := z_S(W) = so(iota3) + u(4)_J + so(K) exactly (dim 3 + 16 + 28 = 47): explicit exact elements (lower bound)
        and a mod-(1000039, sqrt5 - s) kernel (upper bound). K = E9:5 + O7:3' = ker W in E9 + O7; H = hidden 8.
Part T  A5 typing of z from exact traces over the 60 face rotations: 3 | 1+3+3'+4+5 | 2.3+3.3'+2.4+5.
Part C  inside z the A5-stable u(1)+su(2)+su(3) are exactly 4: RW + s + g3' with s in {f1, f3, mu3 f1 + mu1 f3, f4},
        f4 = conj(f3) the 3'-typed su(2) of u(4)_J. All four are I_h-stable.
Part O  obstruction: for every subalgebra h of so(20) containing W and g3', z(h) <= so(1+iota3) + u(4)_J, which commutes
        with so(K); so so(K) <= z(z(h)) in so(20) and in S. No algebra containing RW + g3' and not so(K) is the
        centraliser of anything (a native element or set). Exact centralisers and double centralisers of the four.
Part F  the A5-invariant 3-forms on K form a 2-dim pencil <c_vol, c_om>; exactly one ray is g3'-invariant (the Cartan
        ray c_C); stab_so(K)(c_C) = g3' (dim 8), stab(c_vol) = so(3') + so(5) (13), stab(c_om) and five other tested
        members = the rotation so(3) (3). Jump set on the whole pencil: NOT certified here (see RESULT.md).

Exactness: Q(sqrt5) matrices are pairs of python-flint fmpq_mat (the chained certificates' KM). Centraliser dimensions:
explicit exact independent elements give lower bounds; ranks of the defining linear map mod a degree-1 prime give
upper bounds (rank can only drop under reduction). Each dimension below is stated only where the two meet.
"""
import runpy
import time
from pathlib import Path

import numpy as np

T0 = time.time()
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
gg = runpy.run_path(str(REPO / "claude_team/results/2026-12-07_s4_pencil_generation_with_w/certificate.py"))
g = gg["g"]
(KM, Q5, Fr, krank, br, kinv, permute, mu_of) = (gg[k] for k in ("KM", "Q5", "Fr", "krank", "br", "kinv", "permute",
                                                                  "mu_of"))
(W, Ph, Pc, P1, Pi3, E4, E5, O4, O3p, ID20, ROTS, FPERM) = (gg[k] for k in (
    "W", "Ph", "Pc", "P1", "Pi3", "E4", "E5", "O4", "O3p", "ID20", "ROTS", "FPERM"))
(G3, G3p, G3pROT, F1, F3, E3f) = (gg[k] for k in ("G3", "G3p", "G3pROT", "F1", "F3", "E3f"))
modp, PP, ent = g["modp"], g["PP"], g["ent"]
print(f"[{time.time() - T0:.1f}s] chained: s4.pencil_generation_with_w re-executed (PASS above); its exact objects reused")

CHECKS = []


def ok(cond, msg):
    if not cond:
        raise SystemExit("FAIL: " + msg)
    CHECKS.append(msg)


def span_rank(L):
    return krank([X.vec() for X in L])


def in_S(X):
    return (X + X.T()).zero() and (X * P1).zero() and (X * Pi3 - Pi3 * X).zero()


def commute_all(A, B):
    return all(br(X, Y).zero() for X in A for Y in B)


def indep(L):
    """a maximal independent subfamily of L (exact, greedy)."""
    out = []
    for X in L:
        if span_rank(out + [X]) > len(out):
            out.append(X)
    return out


# ------------------------------------------------------------------ mod-p upper bounds for centraliser dimensions
SO20 = [(i, j) for i in range(20) for j in range(i + 1, 20)]


def rank_modp(M):
    M = M.copy() % PP
    nr, nc = M.shape
    r = 0
    for c in range(nc):
        if r == nr:
            break
        nz = np.flatnonzero(M[r:, c])
        if nz.size == 0:
            continue
        pr = r + int(nz[0])
        if pr != r:
            M[[r, pr]] = M[[pr, r]]
        M[r] = (M[r] * pow(int(M[r, c]), PP - 2, PP)) % PP
        below = r + 1 + np.flatnonzero(M[r + 1:, c])
        if below.size:
            M[below] = (M[below] - (M[below, c][:, None] * M[r][None, :]) % PP) % PP
        r += 1
    return r


def cent_dim_upper(gens, ambient):
    """dim over F_p of {X in so(20) (ambient 'so20') or S (ambient 'S'): [X, a] = 0 for a in gens}; an UPPER bound for
    the dimension over Q(sqrt5)."""
    mats = [modp(X) for X in gens]
    if ambient == "S":
        mats = mats + [modp(Pi3)]
    rows = []
    for (i, j) in SO20:
        E = np.zeros((20, 20), dtype=np.int64)
        E[i, j], E[j, i] = 1, PP - 1
        parts = [((E @ A - A @ E) % PP).reshape(-1) for A in mats]
        if ambient == "S":
            parts.append(E.sum(axis=1) % PP)          # X 1 = 0 (constants killed)
        rows.append(np.concatenate(parts))
    return 190 - rank_modp(np.array(rows, dtype=np.int64))


# ============================================================================ Part Z: z_S(W) exactly
PK = E5 + O3p
PH = E4 + O4
ok((PH - Ph).zero(), "Z0: E9:4 + O7:4 = im Ph, the hidden 8 (H)")
ok((P1 + Pi3 + PK + PH - ID20).zero() and PK.tr() == Q5(8) and (PK * PK - PK).zero(),
   "Z1: R^20 = 1 + iota3 + K + H orthogonally, K = E9:5 + O7:3' of dim 8")
ok((W * P1).zero() and (W * Pi3).zero() and (W * PK).zero() and (Ph * W * Ph - W).zero(),
   "Z2: W kills 1, iota3 and K and is supported on H: K = ker W inside E9 + O7")
ok((W * W + Ph * Q5(15)).zero(), "Z3: W^2 = -15 Ph: J = W/sqrt15 is a complex structure on H (8 = C^4)")
UNIT = [KM.of([[1 if i == j else 0] for i in range(20)]) for j in range(20)]


def frame(P, r):
    cols = []
    for j in range(20):
        c = P * UNIT[j]
        if krank([x.vec() for x in cols + [c]]) > len(cols):
            cols.append(c)
        if len(cols) == r:
            break
    ok(len(cols) == r, f"Z4: frame of rank {r} from projector columns")
    return cols


def so_basis(cols):
    return [a * b.T() - b * a.T() for i, a in enumerate(cols) for b in cols[i + 1:]]


FI, FH, F1c = frame(Pi3, 3), frame(Ph, 8), frame(P1, 1)
E3c = E3f.conj()                                           # face-centroid frame of the Galois conjugate: spans O7:3'
ok((O3p * E3c - E3c).zero() and krank([(E3c * KM.of([[int(i == k)] for i in range(3)])).vec() for k in range(3)]) == 3,
   "Z5: the conjugate centroid frame (3 columns) spans O7:3' (Galois conjugation maps the face 3 to the face 3')")
FK3 = [E3c * KM.of([[int(i == k)] for i in range(3)]) for k in range(3)]
FK5 = frame(E5, 5)
SO_I, SO_K, SO_H, SO_1I = so_basis(FI), so_basis(FK3 + FK5), so_basis(FH), so_basis(F1c + FI)
U_span = [(Y - W * Y * W * Q5(Fr(1, 15))) * Q5(Fr(1, 2)) for Y in SO_H]
U = indep(U_span)
ok(len(U) == 16 and all((br(X, W)).zero() and (Ph * X * Ph - X).zero() for X in U),
   "Z6: u(4)_J = {Y in so(H) : [Y, W] = 0} has the 16 independent exact elements (Y - W Y W/15)/2 (= dim u(4))")
ok(span_rank(SO_I) == 3 and span_rank(SO_K) == 28 and span_rank(SO_1I) == 6, "Z7: dim so(iota3) = 3, so(K) = 28, so(1+iota3) = 6")
ZB = SO_I + U + SO_K
ok(all(in_S(X) and br(X, W).zero() for X in ZB) and span_rank(ZB) == 47,
   "Z8: so(iota3) + u(4)_J + so(K) lies in S, commutes with W, and has dimension 47 (exact lower bound)")
dz = cent_dim_upper([W], "S")
print(f"    dim z_S(W) <= {dz} (mod p)")
ok(dz == 47, "Z9: z_S(W) = so(iota3) + u(4)_J + so(K) exactly (mod-p upper bound 47 = exact lower bound)")
print(f"[{time.time() - T0:.1f}s] Part Z done")

# ============================================================================ Part T: A5 typing (exact traces)
ENT = {k: ent(M) for k, M in (("I", Pi3), ("K", PK), ("H", Ph), ("4", E4), ("5", E5), ("W", W))}


def pw(p, k):
    q = list(range(20))
    for _ in range(k):
        q = [p[i] for i in q]
    return q


def tr_perm(name, p):
    M = ENT[name]
    return sum((M[i][p[i]] for i in range(20)), Q5(0))


CH = []
for p in FPERM:
    c = {}
    for nm in ("I", "K", "H", "4", "5", "W"):
        c[nm] = tr_perm(nm, p)
    for nm in ("I", "K", "H"):
        c[nm + "2"] = tr_perm(nm, pw(p, 2))
        c[nm + "3"] = tr_perm(nm, pw(p, 3))
    CH.append(c)
IRR = {"1": [Q5(1)] * 60, "3": [c["I"] for c in CH], "3'": [c["I"].conj() for c in CH],
       "4": [c["4"] for c in CH], "5": [c["5"] for c in CH]}


def inner(a, b):
    return sum((x * y for x, y in zip(a, b)), Q5(0)) * Q5(Fr(1, 60))


ok(all(inner(IRR[a], IRR[b]) == Q5(int(a == b)) for a in IRR for b in IRR),
   "T1: 1, chi_iota3 (= 3), its conjugate (3'), chi_E9:4 (4), chi_E9:5 (5) are orthonormal over the 60 rotations: the "
   "five irreducible characters of A5")


def decomp(chi):
    m = {k: inner(chi, v) for k, v in IRR.items()}
    ok(all(x.b == 0 and Fr(x.a).denominator == 1 and x.a >= 0 for x in m.values()), "T2: multiplicities are naturals")
    return {k: int(x.a) for k, x in m.items() if int(x.a)}


def lam2(nm):
    return [(c[nm] * c[nm] - c[nm + "2"]) * Q5(Fr(1, 2)) for c in CH]


chi_u = [(c["H"] * c["H"] + c["W"] * c["W"] * Q5(Fr(1, 15))) * Q5(Fr(1, 4)) for c in CH]
TY = {"so(iota3)": decomp(lam2("I")), "u(4)_J": decomp(chi_u), "so(K)": decomp(lam2("K"))}
for k, v in TY.items():
    print(f"    {k}: {v}")
ok(TY["so(iota3)"] == {"3": 1}, "T3: so(iota3) = 3")
ok(TY["u(4)_J"] == {"1": 1, "3": 1, "3'": 1, "4": 1, "5": 1},
   "T4: u(4)_J = 1+3+3'+4+5 (trace of Ad g on u = (chi_H(g)^2 + tr(gW)^2/15)/4, from Ad J = +1 on u, -1 on its complement)")
ok(TY["so(K)"] == {"3": 2, "3'": 3, "4": 2, "5": 1}, "T5: so(K) = so(3'+5) = 2.3 + 3.3' + 2.4 + 5")
ok(sum(TY[k].get("1", 0) for k in TY) == 1, "T6: z^A5 is 1-dimensional, so z^A5 = RW")
print(f"[{time.time() - T0:.1f}s] Part T done")

# ============================================================================ Part C: the A5-stable u(1)+su(2)+su(3) in z
ok(all((permute(W, p) - W).zero() for p in FPERM), "C1: W is A5-invariant; with T6, z^A5 = RW, and A5 (perfect) fixes any "
                                                  "A5-stable u(1) pointwise, so the u(1) is RW")
ok(all(in_S(X) and br(X, W).zero() for X in G3p) and not all(in_S(X) for X in G3),
   "C2: g3' lies in z and the mirror g3 does not lie in S; by the established census they are the only A5-stable su(3) "
   "on the face space, so the su(3) is g3'")
ok(commute_all(SO_I + U, G3p) and span_rank(SO_I + U) == 19, "C3a: so(iota3) + u(4)_J (19) commutes with g3' (exact)")
d3 = cent_dim_upper([W] + G3p, "S")
ok(d3 == 19, f"C3b: z_z(g3') = so(iota3) + u(4)_J exactly (mod-p upper bound {d3} = 19); it has no so(K) part")
F4 = [X.conj() for X in F3]
ok((W.conj() - W).zero() and (Ph.conj() - Ph).zero() and all(br(X, W).zero() and (Ph * X * Ph - X).zero() for X in F4),
   "C4: W and Ph are rational, so f4 := conj(f3) lies in u(4)_J")
RQ = [[[Q5.coerce(x) for x in row] for row in R] for _, R in ROTS]


def equiv(F, Rs):
    """P_g F(e_j) P_g^-1 = sum_i R_ij F(e_i) for all 60 g."""
    return all((permute(F[j], p) - sum((F[i] * R[i][j] for i in range(1, 3)), F[0] * R[0][j])).zero()
               for p, R in zip(FPERM, Rs) for j in range(3))


RQc = [[[x.conj() for x in row] for row in R] for R in RQ]
ok(equiv(F1, RQ) and equiv(F3, RQ), "C5a: f1 and f3 are A5-equivariant for the rotation rep (type 3)")
ok(equiv(F4, RQc) and not equiv(F4, RQ), "C5b: f4 is A5-equivariant for the conjugate rep (type 3'), not type 3")
mu1, mu3, mu4 = mu_of(F1), mu_of(F3), mu_of(F4)
ok(all(m is not None and not m.is_zero() for m in (mu1, mu3, mu4)), f"C6: f1, f3, f4 are su(2)'s: mu1 = {mu1}, mu3 = {mu3}, "
                                                                     f"mu4 = {mu4}")
ok(commute_all(F1, F3) and commute_all(F1, F4) and commute_all(F3, F4) and span_rank(F1 + F3 + F4) == 9,
   "C7: f1, f3, f4 pairwise commute and are independent")
FD = [F1[j] * mu3 + F3[j] * mu1 for j in range(3)]
ok(mu_of(FD) is not None, "C8: the diagonal x -> mu3 f1(x) + mu1 f3(x) is an su(2) (closure ac(a mu1 - c mu3) = 0)")
ok(mu_of([F1[j] + F3[j] * Q5(2) * mu1 * mu3.inverse() for j in range(3)]) is None,
   "C9: an off-solution ratio (a, c) = (1, 2 mu1/mu3) is not closed: the 3-typed su(2) in z_z(g3') are exactly "
   "[a:c] in {[1:0], [0:1], [mu3:mu1]}")
SU2 = {"f1": F1, "f3": F3, "f13": FD, "f4": F4}
for nm, F in SU2.items():
    ok(span_rank(F + [Pc(X) for X in F]) == 3, f"C10[{nm}]: P {nm} P = {nm} (I_h-stable)")
print(f"[{time.time() - T0:.1f}s] Part C done")

# ============================================================================ Part O: centralisers cannot select
CZ = SO_1I + U
ok(commute_all(CZ, [W] + G3p) and span_rank(CZ) == 22, "O1a: so(1+iota3) + u(4)_J (22) commutes with W and g3'")
d22 = cent_dim_upper([W] + G3p, "so20")
ok(d22 == 22, f"O1b: z_so(20)(RW + g3') = so(1+iota3) + u(4)_J exactly (mod-p upper bound {d22} = 22)")
ok(commute_all(SO_K, CZ) and all(in_S(X) for X in SO_K),
   "O2: so(K) (in S) commutes with so(1+iota3) + u(4)_J. Hence for every subalgebra h containing W and g3', in so(20) "
   "or in S, so(K) <= z(z(h)): a centraliser containing W and g3' contains so(K) (dim 28)")
F3s, F4s = indep(F3), indep(F4)
CASES = {
    "f1": ([W] + F1 + G3p, U, 16, SO_I + SO_K + [W], 32),
    "f3": ([W] + F3 + G3p, SO_I + [W] + F4s, 7, SO_K + [W] + F3s, 32),
    "f13": ([W] + FD + G3p, [W] + F4s, 4, SO_I + SO_K + [W] + F3s, 35),
    "f4": ([W] + F4 + G3p, SO_I + [W] + F3s, 7, SO_K + [W] + F4s, 32),
}
CEN = {}
for nm, (h, zc, dzc, zzc, dzzc) in CASES.items():
    ok(all(in_S(X) for X in zc + zzc) and commute_all(zc, h) and span_rank(zc) == dzc,
       f"O3a[{nm}]: explicit z_S(h_{nm}) elements: {dzc} independent, commuting with h (exact lower bound)")
    u1 = cent_dim_upper(h, "S")
    ok(u1 == dzc, f"O3b[{nm}]: dim z_S(RW + {nm} + g3') = {dzc} exactly (mod-p upper bound {u1})")
    ok(commute_all(zzc, zc) and span_rank(zzc) == dzzc,
       f"O3c[{nm}]: explicit z_S(z_S(h_{nm})) elements: {dzzc} independent (exact lower bound)")
    u2 = cent_dim_upper(zc, "S")
    ok(u2 == dzzc, f"O3d[{nm}]: dim z_S(z_S(h_{nm})) = {dzzc} exactly (mod-p upper bound {u2}) > 12: h_{nm} is not a "
                   "centraliser in S")
    CEN[nm] = (dzc, dzzc)
    print(f"    h_{nm} = RW + {nm} + g3': dim z_S = {dzc}, dim z_S z_S = {dzzc}")
print(f"[{time.time() - T0:.1f}s] Part O done")

# ============================================================================ Part F: A5-invariant 3-forms on K
cols = FK3 + FK5
BK = KM.of([[cols[k].entry(i, 0) for k in range(8)] for i in range(20)])
GK = BK.T() * BK
GKi = kinv(GK)
ok(all(GK.entry(i, j).is_zero() for i in range(3) for j in range(3, 8)), "F0: adapted basis of K: 3' part orthogonal to 5 part")


def coord(X):
    return ent(GKi * BK.T() * X * BK)


ok(all((X * PK - PK * X).zero() for X in G3p + SO_K), "F1: g3' and so(K) preserve K, so they act on K-coordinates")
TRI = [(i, j, k) for i in range(8) for j in range(i + 1, 8) for k in range(j + 1, 8)]


def full(comp):
    c = [[[Q5(0)] * 8 for _ in range(8)] for _ in range(8)]
    for (i, j, k), v in comp.items():
        for (a, b, d), s in (((i, j, k), 1), ((j, k, i), 1), ((k, i, j), 1), ((j, i, k), -1), ((i, k, j), -1), ((k, j, i), -1)):
            c[a][b][d] = v * Q5(s)
    return c


def act(x, c):
    """(x.c)_{imn} = -sum_l (x_li c_lmn + x_lm c_iln + x_ln c_iml), on the 56 components i < m < n."""
    out = []
    for (i, m, n) in TRI:
        s = Q5(0)
        for l in range(8):
            if not x[l][i].is_zero():
                s = s + x[l][i] * c[l][m][n]
            if not x[l][m].is_zero():
                s = s + x[l][m] * c[i][l][n]
            if not x[l][n].is_zero():
                s = s + x[l][n] * c[i][m][l]
        out.append(-s)
    return out


def comb(a, c1, b, c2):
    return [[[a * c1[i][j][k] + b * c2[i][j][k] for k in range(8)] for j in range(8)] for i in range(8)]


c_vol = full({(0, 1, 2): Q5(1)})
om = {}
for a in range(3):
    Ra = ent(BK.T() * G3pROT[a] * BK)
    for s in range(3, 8):
        for t in range(s + 1, 8):
            if not Ra[s][t].is_zero():
                om[(a, s, t)] = Ra[s][t]
c_om = full(om)
XR = [coord(X) for X in G3pROT]
XG = [coord(X) for X in G3p]
XSK = [coord(X) for X in SO_K]
ok(all(all(v.is_zero() for v in act(x, c)) for x in XR for c in (c_vol, c_om)),
   "F2: c_vol (volume of 3') and c_om(a, s, t) = <s, R_a t> (3' x Lambda^2 5) are invariant under the rotation so(3) of g3'")
# A5-invariance through two generators of A5 (closure of the two face permutations has 60 elements)


def order(p):
    q, k = list(p), 1
    while q != list(range(20)):
        q, k = [p[i] for i in q], k + 1
    return k


ia = next(i for i, p in enumerate(FPERM) if order(p) == 2)
ib = next(i for i, p in enumerate(FPERM) if order(p) == 3 and order([FPERM[ia][x] for x in p]) == 5)
grp, frontier = {tuple(range(20))}, [tuple(range(20))]
while frontier:
    nxt = []
    for q in frontier:
        for p in (FPERM[ia], FPERM[ib]):
            r_ = tuple(p[q[i]] for i in range(20))
            if r_ not in grp:
                grp.add(r_)
                nxt.append(r_)
    frontier = nxt
ok(len(grp) == 60, "F3: two face rotations (orders 2 and 3, product of order 5) generate the 60 rotations")


def transform(c, gam):
    """(g.c)(u,v,w) = c(g^-1 u, g^-1 v, g^-1 w); invariance <=> c(gu, gv, gw) = c(u, v, w): returns c(g., g., g.)."""
    out = {}
    nzs = [(l, m, n, c[l][m][n]) for l in range(8) for m in range(8) for n in range(8) if not c[l][m][n].is_zero()]
    for (i, j, k) in TRI:
        s = Q5(0)
        for (l, m, n, v) in nzs:
            f = gam[l][i] * gam[m][j] * gam[n][k]
            if not f.is_zero():
                s = s + v * f
        out[(i, j, k)] = s
    return out


for ix in (ia, ib):
    p = FPERM[ix]
    Pg = KM.of([[1 if p[j] == i else 0 for j in range(20)] for i in range(20)])
    ok((Pg * PK - PK * Pg).zero(), "F4: face rotations preserve K")
    gam = coord(Pg)
    for nm, c in (("c_vol", c_vol), ("c_om", c_om)):
        tc = transform(c, gam)
        ok(all((tc[t] - c[t[0]][t[1]][t[2]]).is_zero() for t in TRI), f"F5[{nm}, g{ix}]: A5-invariant")
chiL3 = [(c["K"] * c["K"] * c["K"] - Q5(3) * c["K2"] * c["K"] + Q5(2) * c["K3"]) * Q5(Fr(1, 6))
         for c in CH]
dL3 = decomp(chiL3).get("1", 0)
ok(dL3 == 2, "F6: dim (Lambda^3 K*)^A5 = 2 (exact character of Lambda^3), so the invariant 3-forms are the pencil "
             "a c_vol + b c_om")
# the Cartan ray: the unique g3'-invariant member
v1, v2 = act(XG[3], c_vol), act(XG[3], c_om)
t_ = next(i for i in range(56) if not v2[i].is_zero())
kap = -(v1[t_] * v2[t_].inverse())
c_C = comb(Q5(1), c_vol, kap, c_om)
ok(all(all(v.is_zero() for v in act(x, c_C)) for x in XG), f"F7: c_C = c_vol + kappa c_om is g3'-invariant, kappa = {kap}")
ok(any(not v.is_zero() for v in act(XG[3], c_om)) and any(not v.is_zero() for v in act(XG[3], c_vol)),
   "F8: neither c_vol nor c_om alone is g3'-invariant, and the condition is affine in kappa with nonzero slope: c_C is the "
   "unique g3'-invariant ray of the pencil (the Cartan 3-form of su(3))")


def stab_dim(c):
    return 28 - krank([act(x, c) for x in XSK])


ok(span_rank(SO_K) == 28 and krank([[e for row in x for e in row] for x in XSK]) == 28, "F9: so(K) has 28 independent coordinate matrices")
SD = {"c_C": stab_dim(c_C), "c_vol": stab_dim(c_vol), "c_om": stab_dim(c_om)}
for tq in (Fr(1), Fr(-1), Fr(2), Fr(1, 2), Fr(-3)):
    SD[f"c_vol + ({tq}) c_om"] = stab_dim(comb(Q5(1), c_vol, Q5(tq), c_om))
for k, v in SD.items():
    print(f"    dim stab_so(K)({k}) = {v}")
ok(SD["c_C"] == 8, "F10: stab_so(K)(c_C) = g3' exactly (dim 8, and g3' stabilises it by F7)")
ok(SD["c_vol"] == 13, "F11: stab_so(K)(c_vol) has dim 13 = so(3') + so(5)")
ok(all(SD[k] == 3 for k in SD if k not in ("c_C", "c_vol")),
   "F12: at c_om and at c_vol + t c_om for t = 1, -1, 2, 1/2, -3 the stabiliser is exactly the rotation so(3) (dim 3; "
   "it contains so(3)_rot by F2)")
print(f"[{time.time() - T0:.1f}s] Part F done")

# ============================================================================ Part J: the complete jump set on the pencil
# stab(c) is an ad(so(3)_rot)-submodule of so(K) = 3.spin1 + spin2 + 2.spin3 (integer spins) containing so(3)_rot, so
# dim stab > 3 iff stab meets Z0 := z_so(K)(R3) (dim 6) outside R R3 (a zero-weight vector of an extra summand).
from flint import fmpq, fmpq_mat  # noqa: E402
import sympy as sp  # noqa: E402

R3 = coord(G3pROT[2])


def mm8(a, b):
    return [[sum((a[i][l] * b[l][j] for l in range(8)), Q5(0)) for j in range(8)] for i in range(8)]


cols28 = []
for x in XSK:
    A_, B_ = mm8(x, R3), mm8(R3, x)
    cols28.append([A_[i][j] - B_[i][j] for i in range(8) for j in range(8)])
rows = []
for r in range(64):
    rows.append([cols28[k][r].a for k in range(28)] + [5 * cols28[k][r].b for k in range(28)])
    rows.append([cols28[k][r].b for k in range(28)] + [cols28[k][r].a for k in range(28)])
Mr = fmpq_mat(len(rows), 56, [fmpq(Fr(v).numerator, Fr(v).denominator) for r_ in rows for v in r_])
Rr, rk = Mr.rref()
ok(rk == 44, "J1: the realified system [X, R3] = 0 on so(K) has rank 44: dim_Q(sqrt5) Z0 = (56 - 44)/2 = 6 (exact)")
piv = [next(j for j in range(56) if Rr[i, j] != 0) for i in range(rk)]
Z0 = []
for f in (j for j in range(56) if j not in piv):
    v = [fmpq(0)] * 56
    v[f] = fmpq(1)
    for i, pj in enumerate(piv):
        v[pj] = -Rr[i, f]
    b = [Q5(Fr(int(v[k].p), int(v[k].q)), Fr(int(v[k + 28].p), int(v[k + 28].q))) for k in range(28)]
    if krank(Z0 + [b]) > len(Z0):
        Z0.append(b)
ok(len(Z0) == 6, "J2: an exact Q(sqrt5)-basis of Z0 (6 vectors)")
Z0x = [[[sum((a[k] * XSK[k][i][j] for k in range(28)), Q5(0)) for j in range(8)] for i in range(8)] for a in Z0]
flat = lambda x: [e for row in x for e in row]  # noqa: E731
ok(all(all((u - w).is_zero() for u, w in zip(flat(mm8(x, R3)), flat(mm8(R3, x)))) for x in Z0x),
   "J3: every Z0 element commutes with R3 (exact)")
Q0 = []
for x in Z0x:
    if krank([flat(R3)] + [flat(y) for y in Q0] + [flat(x)]) == len(Q0) + 2:
        Q0.append(x)
ok(len(Q0) == 5, "J4: Z0 = R R3 + span Q0 with 5 exact vectors Q0")
t, s5 = sp.symbols("t"), sp.sqrt(5)


def sy(x):
    return sp.Rational(Fr(x.a).numerator, Fr(x.a).denominator) + sp.Rational(Fr(x.b).numerator, Fr(x.b).denominator) * s5


Ac, Bc = [act(x, c_vol) for x in Q0], [act(x, c_om) for x in Q0]
Nt = sp.Matrix(56, 5, lambda i, j: sy(Ac[j][i]) + t * sy(Bc[j][i]))
p = sp.Poly(sp.expand((Nt.T * Nt).applyfunc(sp.expand).det(method="berkowitz")), t)
# real t is a jump iff N(t) has a kernel iff the Gram determinant p(t) = det(N(t)^T N(t)) vanishes
kq = sy(kap)
ok(p.degree() == 10 and sp.simplify(p.LC()) != 0, "J5: p(t) = det(N(t)^T N(t)) has degree 10 (exact, sympy over Q(sqrt5))")
den = sp.Poly(t ** 4 * (t - kq) ** 2, t)
q4, rem = sp.div(p, den, t)
ok(sp.simplify(rem.as_expr()) == 0 and sp.Poly(q4, t).degree() == 4,
   "J6: p(t) = t^4 (t - kappa)^2 q4(t) exactly, q4 of degree 4 over Q(sqrt5)")
q4e = sp.expand(q4.as_expr())
q4c = sp.expand(q4e.subs(s5, -s5))
Nq = sp.Poly(sp.expand(q4e * q4c), t)
ok(all(cf.is_rational for cf in Nq.all_coeffs()), "J7: the norm N(q4) = q4 * conj(q4) lies in Q[t] (degree 8)")
ok(Nq.count_roots() == 0, "J8: N(q4) has no real root (exact Sturm count over Q), so q4 has no real root")
ok(sp.simplify(Nq.eval(0)) != 0 and sp.simplify(sp.Poly(q4e, t).eval(kq)) != 0,
   "J9: q4(0) != 0 and q4(kappa) != 0: t = 0 and t = kappa have multiplicity exactly 4 and 2 in p")
print("    p(t) = lc t^4 (t - kappa)^2 q4(t), q4 without real roots; real jumps exactly t = 0 (c_vol) and t = kappa (c_C)")
print(f"[{time.time() - T0:.1f}s] Part J done")

print(f"PASS s4.centraliser_w_colour_3form: {len(CHECKS)} named checks ({len(set(CHECKS))} distinct), {time.time() - T0:.1f} s")
print("  exact: z_S(W) = so(iota3) + u(4)_J + so(3'+5), dim 47, typed 3 | 1+3+3'+4+5 | 2.3+3.3'+2.4+5;")
print("  exact: its A5-stable u(1)+su(2)+su(3) are exactly 4: RW + {f1, f3, mu3 f1 + mu1 f3, f4} + g3' (all I_h-stable);")
print("  exact: every centraliser (in so(20) or S) containing W and g3' contains so(3'+5): no centraliser principle can")
print("         cut so(3'+5) to su(3); z_S of the four = 16 / 7 / 4 / 7, double centralisers 32 / 32 / 35 / 32;")
print("  exact: A5-invariant 3-forms on 3'+5 = a 2-dim pencil; the g3'-invariant (Cartan) ray is unique and its")
print("         so(3'+5)-stabiliser is exactly g3' (8); c_vol gives so(3')+so(5) (13); every other member of the")
print("         real pencil (all t != 0, kappa, and c_om) gives exactly the rotation so(3) (3): the complete jump set.")
