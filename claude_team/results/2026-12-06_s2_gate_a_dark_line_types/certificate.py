#!/usr/bin/env python3
"""s2 · P2.3 · the c-slot: A5 types of every line of K_c on the bridge orbit, and which native objects name them.

K_c = H + c·Abar_D (the Q chronology; Q = Q2/2 pulled through the dictionary D and A5-twirled; Q82/Q85, s2 c-fibre,
s3 census, s2 c-structure). Everything below is exact (int64 with an overflow guard, fractions, python-flint fmpq_mat,
the engine's Q(sqrt5)).

  Part 0  provenance; the 60 code rotations commute with H and Abar_D0; A5 has exactly 4 orbits on the 64 codes,
          separated by the face count n_F (= M·1) with values 0, 5 (12 codes each) and 1, 4 (20 codes each);
          the parity character is w63 = (-1)^{n_F}; the U_h support is {n_F in {1, 4}}.
  Part 1  (all classes) the Walsh x A5 multiplicity table of the code space. Ten components have multiplicity 1
          ("rigid"); five have multiplicity 2 ("soft": W2·5, W3·3, W3·3', W3·4, W4·5).
  Part 2  (all 768 classes) every Abar_D is a scalar on each rigid component, so the ten rigid components are
          D-independent eigenspaces of every K_c. Only the soft components carry D-dependent eigenvectors.
  Part 3  (bridge orbit) the exact A5 type of each of the 18 lines (h, lambda), and its rigid/soft status.
  Part 4  native names: n_F - 5/2 spans the Walsh-2 singlet (16, 3); 1_{U_h support} - 5/8 spans the Walsh-4 singlet
          (16, 2/3); the vertex dipole spans the Walsh-1 line of type 3; w63·S5 (the parity twist of the P5 source)
          spans the Walsh-4 quartet (16, 3/2). The native 5-sources in Walsh 2 (P13's V5, the face 5 through M) are
          not eigenvectors: each spreads over both soft 5-lines, with exact weights.
  Part 5  the 14 observed-dark walls typed: 10 have a rigid (canonically named) dark partner, 4 a soft one. A
          collision principle with canonical names therefore has 10 solutions; with A5-invariant (face-count) names 3
          (40/33, 40/27, 48); with the parity line 1 (c = 48, the U_h-support singlet). Class-wide census of the
          parity-singlet walls.

Run from this folder: python certificate.py   (exit 0 = every check passed)
Negative control:      python certificate.py --negative-control   (must exit 1)
"""
from __future__ import annotations

import pathlib
import sys
import time
from collections import Counter
from fractions import Fraction as Fr

import numpy as np
import sympy as sp
import flint

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-04_s3_channel_resolved_susceptibility"))
import hidden8 as h8  # noqa: E402  (s3's exact hidden-8 source construction, reused unmodified)
from cathedral_engine import geometry, histories  # noqa: E402
from cathedral_engine.fields import Q5  # noqa: E402

NEG = "--negative-control" in sys.argv
T0 = time.time()
NCHK = 0


def check(cond, msg):
    global NCHK
    if not bool(cond):
        print("FAIL:", msg)
        sys.exit(1)
    NCHK += 1
    print("  ok", msg)


N = 64
BIG = 1 << 62
B = h8.build()
W = np.array(B["W"], dtype=np.int64)
H = np.array(B["H"], dtype=np.int64)
S5 = np.array(B["S5"], dtype=np.int64)
S3 = np.array(B["S3"], dtype=np.int64)
Mm = np.array(histories.M_matrix(), dtype=np.int64)
Q2 = histories.Q2().astype(np.int64)
CP = [np.array(p) for p in histories.a5_on_codes()]
ROT = geometry.a5_rotations()
CLS = [geometry.a5_class_of(R) for g, R in ROT]
REP = {}
for i, c in enumerate(CLS):
    REP.setdefault(c, i)
CT = geometry.a5_character_table()
classes = histories.a5_classes()
sel = histories.selected_orbit()
SEL = set(sel["classes"])
D0 = h8.D0
pc = np.array([bin(h).count("1") for h in range(N)])


def mul(Am, Bm):
    assert int(np.abs(Am).max()) * int(np.abs(Bm).max()) * Am.shape[1] < BIG, "int64 overflow guard"
    return Am @ Bm


def A240(D):
    """240·Abar_D exactly (int64), as in s2.gate_a_c_structure."""
    idx = np.array(histories.dictionary_index(D))
    X = np.zeros((N, N), dtype=np.int64)
    X[np.ix_(idx, idx)] = Q2
    Y2 = 2 * np.eye(N, dtype=np.int64) - X
    Y = Y2.T @ Y2
    out = np.zeros((N, N), dtype=np.int64)
    for p in CP:
        out += Y[np.ix_(p, p)]
    return out


def perm_mat(p):
    P = np.zeros((N, N), dtype=np.int64)
    P[np.arange(N), p] = 1
    return P


def fq(M, den=1):
    r, c = M.shape
    return flint.fmpq_mat(r, c, [flint.fmpq(int(v), den) for v in np.asarray(M).flatten()])


def fq_frac(rows):
    r, c = len(rows), len(rows[0])
    return flint.fmpq_mat(r, c, [flint.fmpq(x.numerator, x.denominator) for row in rows for x in row])


def fr(q):
    return Fr(int(q.p), int(q.q))


def ident(n):
    return flint.fmpq_mat(n, n, [flint.fmpq(int(i == j)) for i in range(n) for j in range(n)])


def polymat(coeffs, C):
    R = flint.fmpq_mat(C.nrows(), C.nrows())
    for cf in coeffs:
        R = R * C + ident(C.nrows()) * cf
    return R


def tr(M):
    return sum((M[i, i] for i in range(M.nrows())), flint.fmpq(0))


def iszero(M):
    return all(M[i, j] == 0 for i in range(M.nrows()) for j in range(M.ncols()))


def sq(x):
    return sp.Rational(int(x.p), int(x.q)) if hasattr(x, "p") else sp.Rational(x)


PM = {c: perm_mat(CP[i]) for c, i in REP.items()}
WB = {k: W[:, [m for m in range(N) if pc[m] == k]] for k in range(7)}        # Walsh block k, W_kᵀ W_k = 64 I

# ------------------------------------------------------------------------------------------------ Part 0
print("Part 0: provenance, the A5 orbits on the 64 codes, and the face count")
A0 = A240(D0)
check(D0 in SEL and len(SEL) == 8 and sel["is_one_q24_orbit"] and np.array_equal(A0, np.array(h8.abar240(D0), dtype=np.int64)),
      "D0 = (0,2,4,6,10,9) is in the Q64 selection (the bridge orbit, 8 classes); this twirl equals s3's hidden8.abar240")
check(all(np.array_equal(P @ A0, A0 @ P) and np.array_equal(P @ H, H @ P) for P in (perm_mat(p) for p in CP)),
      "all 60 code rotations commute with 240·Abar_D0 and with H: every eigenspace of (H, Abar_D0) is an A5-module")
check(Counter(CLS) == Counter({"1": 1, "2": 15, "3": 20, "5A": 12, "5B": 12}),
      "the 60 code rotations carry the engine's class labels (from the exact rotation traces), in a5_on_codes order")
nF = Mm.sum(axis=1)
seen, orbs = set(), []
for s in range(N):
    if s not in seen:
        o = sorted({int(p[s]) for p in CP})
        seen |= set(o)
        orbs.append(o)
orb_nf = sorted((len(o), sorted({int(nF[s]) for s in o})) for o in orbs)
check(orb_nf == [(12, [0]), (12, [5]), (20, [1]), (20, [4])],
      "A5 has exactly 4 orbits on the 64 hemisphere codes; the face count n_F = M·1 is constant on each and separates "
      "them: n_F = 0, 5 on the two 12-orbits and 1, 4 on the two 20-orbits")
w63 = W[:, 63]
check(np.array_equal(w63, (-1) ** nF), "the parity character is a function of the face count: w63(s) = (-1)^{n_F(s)}")
u40 = np.array([int(s in histories.uh_support()) for s in range(N)], dtype=np.int64)
check(np.array_equal(u40, ((nF == 1) | (nF == 4)).astype(np.int64)) and u40.sum() == 40,
      "the U_h support (40 words carrying 1 or 4 faces, histories.uh_support) is the union of the two 20-orbits")

# ------------------------------------------------------------------------------------------------ Part 1
print("Part 1: the Walsh x A5 multiplicity table of the code space (D-independent)")
mult = {}
for k in range(7):
    Wk = WB[k]
    chi = {c: Q5(Fr(int(np.trace(Wk.T @ PM[c] @ Wk)), 64)) for c in PM}
    mult[k] = geometry.decompose_character(chi)
expected_mult = {0: {"1": 1}, 1: {"3": 1, "3'": 1}, 2: {"1": 1, "4": 1, "5": 2}, 3: {"3": 2, "3'": 2, "4": 2},
                 4: {"1": 1, "4": 1, "5": 2}, 5: {"3": 1, "3'": 1}, 6: {"1": 1}}
check(mult == expected_mult,
      "Walsh 0 = 1; Walsh 1 = 3+3'; Walsh 2 = 1+4+2·5; Walsh 3 = 2·3+2·3'+2·4; Walsh 4 = 1+4+2·5; Walsh 5 = 3+3'; "
      "Walsh 6 = 1 (exact characters of the signed code action on each block)")
RIGID = [(k, r) for k in range(7) for r, m in mult[k].items() if m == 1]
SOFT = [(k, r) for k in range(7) for r, m in mult[k].items() if m == 2]
check(len(RIGID) == 10 and len(SOFT) == 5 and sum(mult[k][r] * int(r[0]) for k in range(7) for r in mult[k]) == 64,
      "ten rigid components (multiplicity 1) and five soft components (multiplicity 2: W2·5, W3·3, W3·3', W3·4, W4·5); "
      "dimensions add to 64")
check(sum(m for k in range(7) for r, m in mult[k].items() if r == "1") == len(orbs),
      "the trivial multiplicity of the code space (4 singlets: W0, W2, W4, W6) equals the number of A5 orbits (Burnside)")

# ------------------------------------------------------------------------------------------------ Part 2
print("Part 2: on all 768 classes, every Abar_D is a scalar on each rigid component (D-independent eigenspaces)")
# rational rigid components: isotypic projector (dim/60)·sum chi(g) P_g for chi in {1, 4}, times the Walsh projector
chi_int = {r: {c: int(CT["table"][c][r].a) for c in CT["classes"]} for r in ("1", "4")}
iso = {r: sum(chi_int[r][CLS[i]] * perm_mat(CP[i]) for i in range(60)) for r in ("1", "4")}   # 60/dim · e_r
Pi = {k: WB[k] @ WB[k].T for k in range(7)}                                                      # 64 · Walsh proj
RAT = [(k, r) for (k, r) in RIGID if r in ("1", "4")]
Erig = {kr: mul(Pi[kr[0]], iso[kr[1]]) for kr in RAT}
check(all(np.array_equal(mul(E, E), E * (64 * 60 // int(kr[1]))) for kr, E in Erig.items()),
      "the six rational rigid projectors (W0·1, W2·1, W2·4, W4·1, W4·4, W6·1) are exact idempotents (up to 64·60/dim)")
# W1 and W5: the commutant of A5 on 3+3' is span{I, Z}, Z = (sum over 5A - sum over 5B) compressed (rational)
Zk = {}
for k in (1, 5):
    Wk = WB[k]
    Zk[k] = sum((1 if CLS[i] == "5A" else -1) * (Wk.T @ perm_mat(CP[i]) @ Wk) for i in range(60) if CLS[i] in ("5A", "5B"))
lam_rig = {}
ok_rat = ok_w15 = True
for D in classes:
    A = A240(D)
    for kr, E in Erig.items():
        X = mul(mul(E, A), E)
        r0, c0 = np.argwhere(E != 0)[0]
        lam = Fr(int(X[r0, c0]), int(E[r0, c0]) * (64 * 60 // int(kr[1])))
        ok_rat &= bool(np.all(X.astype(object) * lam.denominator == E.astype(object) * lam.numerator * (64 * 60 // int(kr[1]))))
        lam_rig[(D, kr)] = lam / 240
    for k in (1, 5):
        Wk = WB[k]
        C = Wk.T @ A @ Wk                                   # 64·240 · compression
        Z = Zk[k]
        # C = alpha I + beta Z: solve from entries, then check every entry
        i0, j0 = next((i, j) for i in range(6) for j in range(6) if i != j and Z[i, j] != 0)
        beta = Fr(int(C[i0, j0]), int(Z[i0, j0]))
        alpha = Fr(int(C[0, 0])) - beta * int(Z[0, 0])
        ok_w15 &= all(Fr(int(C[i, j])) == alpha * (i == j) + beta * int(Z[i, j]) for i in range(6) for j in range(6))
check(ok_rat, "every class D (768): Abar_D acts as a scalar on each of the six rational rigid components")
check(ok_w15, "every class D (768): the Walsh-1 and Walsh-5 compressions of Abar_D lie in span{I, Z}, the commutant of "
      "A5 on 3+3', so Abar_D is a scalar on each of the four rigid components W1·3, W1·3', W5·3, W5·3'")
print("     => the 10 rigid components are D-independent eigenspaces of every K_c; only the soft ones can move with D")

# ------------------------------------------------------------------------------------------------ Part 3
print("Part 3: the 18 lines of K_c on the bridge orbit, with exact A5 types")
xs = sp.symbols("x")
LINES = {}          # (k, label) -> dict(lam=Q5, mult, dec, E (fmpq on block k), C, other root for quadratics)
for k in range(7):
    Wk = WB[k]
    C = fq(Wk.T @ A0 @ Wk, 64 * 240)
    Pk = {c: fq(Wk.T @ PM[c] @ Wk, 64) for c in PM}
    cp = C.charpoly()
    P = sp.Poly([sq(cf) for cf in reversed(cp.coeffs())], xs)
    _, facs = sp.factor_list(P)
    m = sp.Poly(1, xs)
    for f, e in facs:
        m = m * f
    check(iszero(polymat([flint.fmpq(int(sp.Rational(c).p), int(sp.Rational(c).q)) for c in m.all_coeffs()], C)),
          f"Walsh {k}: the squarefree part of the characteristic polynomial annihilates the compression (diagonalisable)")
    for f, e in facs:
        g = sp.Poly(sp.quo(m.as_expr(), f.as_expr(), xs), xs)
        s_, t_, h_ = sp.gcdex(f.as_expr(), g.as_expr(), xs)
        assert sp.simplify(h_ - 1) == 0
        tg = sp.Poly(sp.expand(t_ * g.as_expr()), xs)
        E = polymat([flint.fmpq(int(sp.Rational(c).p), int(sp.Rational(c).q)) for c in tg.all_coeffs()], C)
        assert E * E == E and E * C == C * E and tr(E) == f.degree() * e
        t0 = {c: Q5(fr(tr(Pk[c] * E))) for c in Pk}
        t1 = {c: Q5(fr(tr(Pk[c] * E * C))) for c in Pk}
        lc = [Fr(int(sp.Rational(v).p), int(sp.Rational(v).q)) for v in f.monic().all_coeffs()]
        if f.degree() == 1:
            lam = Q5(-lc[1])
            LINES[(k, lam)] = dict(lam=lam, mult=e, dec=geometry.decompose_character(t0), E=E, C=C, other=None)
        else:
            bb, cc = lc[1], lc[2]
            disc = bb * bb - 4 * cc
            r2 = sp.sqrt(sp.Rational(disc.numerator, disc.denominator) / 5)
            assert r2.is_rational and r2 != 0, "quadratic factor not split in Q(sqrt5)"
            r2 = Fr(int(r2.p), int(r2.q))
            for sg in (1, -1):
                lam, lamp = Q5(-bb / 2, sg * r2 / 2), Q5(-bb / 2, -sg * r2 / 2)
                chi = {c: (t1[c] - lamp * t0[c]) / (lam - lamp) for c in Pk}
                LINES[(k, lam)] = dict(lam=lam, mult=e, dec=geometry.decompose_character(chi), E=E, C=C, other=lamp)
r5 = Q5(0, 1)
TYPES = {(0, Q5(0)): {"1": 1},
         (1, Q5(Fr(11, 6)) + r5 / 15): {"3": 1}, (1, Q5(Fr(11, 6)) - r5 / 15): {"3'": 1},
         (2, Q5(3)): {"1": 1}, (2, Q5(Fr(4, 3))): {"4": 1}, (2, Q5(Fr(7, 5))): {"5": 1}, (2, Q5(Fr(29, 15))): {"5": 1},
         (3, Q5(Fr(33, 20))): {"4": 1}, (3, Q5(Fr(27, 20))): {"4": 1},
         (3, Q5(Fr(47, 30))): {"3": 1, "3'": 1}, (3, Q5(Fr(43, 30))): {"3": 1, "3'": 1},
         (4, Q5(Fr(2, 3))): {"1": 1}, (4, Q5(Fr(3, 2))): {"4": 1}, (4, Q5(Fr(6, 5))): {"5": 1}, (4, Q5(Fr(22, 15))): {"5": 1},
         (5, Q5(Fr(7, 6)) + r5 / 15): {"3": 1}, (5, Q5(Fr(7, 6)) - r5 / 15): {"3'": 1},
         (6, Q5(1)): {"1": 1}}
check({kl: v["dec"] for kl, v in LINES.items()} == TYPES,
      "bridge orbit: the 18 lines (Walsh k, lambda) and their exact A5 types (table in RESULT.md); every eigenspace is an "
      "isotypic piece, and the two 6-dim Walsh-3 lines (47/30, 43/30) are each 3+3'")
check(len({(2 * k * (6 - k), v["lam"]) for (k, _), v in LINES.items()}) == 18,
      "no two Walsh blocks share a line (h, lambda): these are the 18 distinct lines of s2.gate_a_c_structure")
for (k, _), v in LINES.items():
    v["rigid"] = all(mult[k][r] == 1 for r in v["dec"])
rig_lines = sorted((2 * k * (6 - k), float(v["lam"])) for (k, _), v in LINES.items() if v["rigid"])
check(len(rig_lines) == 10 and all(v["rigid"] == (not any(mult[k][r] == 2 for r in v["dec"])) for (k, _), v in LINES.items()),
      "bridge orbit: exactly 10 of the 18 lines are rigid components (D-independent subspaces by Part 2); the other 8 "
      "lines are eigenvectors of Abar_D0 inside the soft components (W2·5, W3·4 = P3+-, W3·(3+3'), W4·5)")


def weight(kl, X):
    """Exact weight of a 64 x r source X (entries int or Q5) on line kl: Tr(Xᵀ E_line X), a Q5 number."""
    k = kl[0]
    v = LINES[kl]
    Wk = WB[k]
    Xa = np.array([[Fr(x.a) if isinstance(x, Q5) else Fr(int(x)) for x in row] for row in np.asarray(X, dtype=object)], dtype=object)
    Xb = np.array([[Fr(x.b) if isinstance(x, Q5) else Fr(0) for x in row] for row in np.asarray(X, dtype=object)], dtype=object)
    Ya = fq_frac((Wk.T.astype(object).dot(Xa) / 8).tolist())
    Yb = fq_frac((Wk.T.astype(object).dot(Xb) / 8).tolist())

    def T(Z):
        return (Q5(fr(tr(Ya.transpose() * Z * Ya))) + Q5(fr(tr(Yb.transpose() * Z * Yb))) * 5
                + Q5(0, fr(tr(Ya.transpose() * Z * Yb)) + fr(tr(Yb.transpose() * Z * Ya))))
    if v["other"] is None:
        return T(v["E"])
    return (T(v["E"] * v["C"]) - v["other"] * T(v["E"])) / (v["lam"] - v["other"])


def support(X):
    return {kl: w for kl in LINES if (w := weight(kl, X)) != 0}


# ------------------------------------------------------------------------------------------------ Part 4
print("Part 4: which native objects name which lines (exact weights)")
col = lambda v: np.asarray(v, dtype=np.int64).reshape(N, 1)  # noqa: E731
L = lambda k, a, b=0: (k, Q5(a, b))  # noqa: E731
sup5, sup3, sup63 = support(S5), support(S3), support(col(w63))
check(set(sup5) == {L(2, Fr(4, 3))} and set(sup3) == {L(3, Fr(27, 20)), L(3, Fr(33, 20))} and set(sup63) == {L(6, 1)},
      "observed carriers: S5 lies on the rigid line (16, 4/3) (W2·4); S3 spreads over the two soft W3·4 lines P3+-; "
      "w63 is the rigid line (0, 1)")
supF = support(col(nF))
check(set(supF) == {L(0, 0), L(2, 3)} and supF[L(0, 0)] == Q5(64 * Fr(5, 2) ** 2) and supF[L(2, 3)] == Q5(240),
      "the face count n_F = M·1 has weight only on (0, 0) and on the Walsh-2 singlet (16, 3): n_F - 5/2 spans the "
      "dark line (16, 3) (weights 400 and 240 = |n_F - 5/2|^2)")
check(np.array_equal(mul(A0, col(2 * nF - 5)), 3 * 240 * col(2 * nF - 5)),
      "direct check: Abar_D0 (n_F - 5/2) = 3 (n_F - 5/2)")
supU = support(col(u40))
check(set(supU) == {L(0, 0), L(4, Fr(2, 3))} and np.array_equal(mul(A0, col(8 * u40 - 5)), 160 * col(8 * u40 - 5)),
      "the U_h-support indicator has weight only on (0, 0) and on the Walsh-4 singlet (16, 2/3): 1_supp - 5/8 spans the "
      "dark line (16, 2/3), the gap-wall partner of the parity line (Abar_D0 (8·1_supp - 5) = (2/3)(8·1_supp - 5))")
check(np.array_equal(8 * u40 - 5, w63 * (2 * nF - 5)),
      "and 8·1_supp - 5 = (-1)^{n_F}(2 n_F - 5): the Walsh-4 singlet is the parity twist of the Walsh-2 singlet")
tw5 = w63.reshape(N, 1) * S5
supT = support(tw5)
check(set(supT) == {L(4, Fr(3, 2))} and np.array_equal(mul(A0, tw5), 360 * tw5),
      "the parity twist w63·S5 of the P5 source lies exactly on the rigid Walsh-4 line (16, 3/2), the 'dark quartet' of "
      "Q85's wall c = 40/3 (Abar_D0 w63·S5 = (3/2) w63·S5)")
# vertex dipole: s -> sum over chosen vertices of the position vector (Q(sqrt5) entries)
Pv = geometry.vertices("icosahedron")
chosen = [histories.chosen(s) for s in range(N)]
DIP = np.array([[sum((Pv[v][j] for v in chosen[s]), Q5(0)) for j in range(3)] for s in range(N)], dtype=object)
supD = support(DIP)
lam3 = Q5(Fr(11, 6)) + r5 / 15
check(set(supD) == {(1, lam3)} and supD[(1, lam3)] != 0,
      "the vertex dipole (code s -> sum of the chosen position vectors, exact over Q(sqrt5)) lies exactly on the rigid "
      "Walsh-1 line (10, 11/6 + sqrt5/15) of type 3")
DIPc = np.array([[Q5(x.a, -x.b) for x in row] for row in DIP], dtype=object)
supDc = support(DIPc)
check(set(supDc) == {(1, Q5(Fr(11, 6)) - r5 / 15)},
      "its Galois conjugate (the great-icosahedron embedding) lies exactly on the 3' line (10, 11/6 - sqrt5/15)")
# soft lines: native 5-sources in Walsh 2
P13 = histories.P13_projector()
W2 = WB[2]
P13w2 = [[sum((W2[a, i] * W2[b, j] * P13[a][b] for a in range(N) for b in range(N) if P13[a][b] != 0), Q5(0)) / 64
          for j in range(15)] for i in range(15)]
P13w2 = np.array(P13w2, dtype=object)


def weight_block(kl, Y):
    """Tr(E_line Y) for a k-block matrix Y in orthonormal Walsh coordinates (Q5 entries)."""
    v = LINES[kl]
    Ya = fq_frac([[Fr(x.a) for x in r] for r in Y])
    Yb = fq_frac([[Fr(x.b) for x in r] for r in Y])

    def T(Z):
        return Q5(fr(tr(Z * Ya)), fr(tr(Z * Yb)))
    if v["other"] is None:
        return T(v["E"])
    return (T(v["E"] * v["C"]) - v["other"] * T(v["E"])) / (v["lam"] - v["other"])


wP = {kl: weight_block(kl, P13w2) for kl in LINES if kl[0] == 2}
check(wP[L(2, 3)] == 0 and wP[L(2, Fr(4, 3))] == 0 and wP[L(2, Fr(7, 5))] + wP[L(2, Fr(29, 15))] == 5
      and wP[L(2, Fr(7, 5))] != 0 and wP[L(2, Fr(29, 15))] != 0,
      f"P13's Walsh-2 part V5 (the native quadrupole, rank 5) is not an eigenspace: Tr(E P13) = {wP[L(2, Fr(7, 5))]} on "
      f"(16, 7/5) and {wP[L(2, Fr(29, 15))]} on (16, 29/15); it names neither soft 5-line")
fperms, cperms = h8.face_permutations()
assert tuple(cperms) == tuple(tuple(p) for p in CP)
chi5 = {c: int(CT["table"][c]["5"].a) for c in CT["classes"]}
F5 = np.zeros((20, 20), dtype=np.int64)
for i, fp in enumerate(fperms):
    Pf = np.zeros((20, 20), dtype=np.int64)
    Pf[np.arange(20), fp] = 1
    F5 += chi5[CLS[i]] * Pf                                    # 12 · e_5 on the faces
MF5 = mul(Mm, F5)
supM5 = support(MF5)
check(set(supM5) == {L(2, Fr(7, 5)), L(2, Fr(29, 15))},
      f"the face 5 carried by M (M·e_5) lies in W2·5 but spreads over both soft lines, weights "
      f"{supM5[L(2, Fr(7, 5))] / 144} and {supM5[L(2, Fr(29, 15))] / 144}: it names neither")
check(supM5[L(2, Fr(7, 5))] * wP[L(2, Fr(29, 15))] != supM5[L(2, Fr(29, 15))] * wP[L(2, Fr(7, 5))],
      "the two native 5-sources in Walsh 2 split differently (30 : 10 versus 25/8 : 15/8): they are different copies of "
      "5, and neither is an eigenvector of Abar_D0")
supM = support(Mm)
print("     face incidence M (64 x 20) sees:", sorted((2 * k * (6 - k), str(l)) for (k, l) in supM))
check(all(k <= 3 for (k, _) in supM) and L(2, 3) in supM and (1, lam3) in supM,
      "M reaches only Walsh <= 3 (no Walsh-4 line, no Walsh-5 line, no parity): it sees (16, 3) and both W1 lines")

# ------------------------------------------------------------------------------------------------ Part 5
print("Part 5: the 14 observed-dark walls of s2.gate_a_c_structure, typed by their dark partner")
OBS = {"parity": (6, Q5(1)), "P5": (2, Q5(Fr(4, 3))), "P3-": (3, Q5(Fr(27, 20))), "P3+": (3, Q5(Fr(33, 20)))}
obsset = set(OBS.values())


def hl(kl):
    return Q5(2 * kl[0] * (6 - kl[0])), LINES[kl]["lam"]


walls = []
for on, ok in OBS.items():
    for kl in LINES:
        if kl in obsset:
            continue
        (h1, l1), (h2, l2) = hl(ok), hl(kl)
        if l1 == l2:
            continue
        cst = (h2 - h1) / (l1 - l2)
        if cst > 0:
            walls.append((cst, on, kl))
check(len(walls) == 14 and len({w[0] for w in walls}) == 14,
      "exactly 14 crossings of an observed line with a dark line at c > 0 (= s2.gate_a_c_structure), 14 distinct values")
rig_w = sorted((w for w in walls if LINES[w[2]]["rigid"]), key=lambda w: w[0])
soft_w = sorted((w for w in walls if not LINES[w[2]]["rigid"]), key=lambda w: w[0])
for cst, on, kl in sorted(walls, key=lambda w: w[0]):
    v = LINES[kl]
    print(f"       c = {cst} (~{float(cst):.4f}): {on} meets W{kl[0]} line {v['lam']} type {v['dec']} "
          f"{'RIGID' if v['rigid'] else 'soft'}")
check(len(rig_w) == 10 and len(soft_w) == 4,
      "10 of the 14 walls have a rigid (canonically named, D-independent) dark partner; 4 have a soft partner "
      "(W2·5: 24/7, 120/17, 40; W4·5: 120/7)")
check(sorted(w[0] for w in soft_w) == sorted([Q5(Fr(24, 7)), Q5(Fr(120, 17)), Q5(40), Q5(Fr(120, 7))]),
      "the soft walls are 24/7, 120/17 and 40 (W2·5) and 120/7 (W4·5)")
sing = sorted((w for w in rig_w if LINES[w[2]]["dec"] == {"1": 1}), key=lambda w: w[0])
check([(w[0], w[1]) for w in sing] == [(Q5(Fr(40, 33)), "P3-"), (Q5(Fr(40, 27)), "P3+"), (Q5(48), "parity")],
      "with A5-invariant (face-count) names only: 3 walls, 40/33 and 40/27 (P3-+ meet n_F - 5/2) and 48 (parity meets "
      "the U_h-support singlet)")
par = [w for w in walls if w[1] == "parity"]
check(len(par) == 1 and par[0][0] == Q5(48) and par[0][2] == L(4, Fr(2, 3)),
      "the parity line meets exactly one dark line, the U_h-support singlet (16, 2/3), at c = 48")
# class-wide census: parity (0, 1) meets the rigid singlets (16, lambda) at c = 16/(1 - lambda) iff lambda < 1
cen = Counter()
for D in classes:
    l2, l4 = lam_rig[(D, (2, "1"))], lam_rig[(D, (4, "1"))]
    cen[(l2 < 1, l4 < 1)] += 1
print("     census over 768 classes, (W2 singlet slope < 1, W4 singlet slope < 1):", dict(cen))
check(lam_rig[(D0, (2, "1"))] == 3 and lam_rig[(D0, (4, "1"))] == Fr(2, 3),
      "Part 2's class-wide singlet slopes reproduce D0's lines (16, 3) and (16, 2/3)")
check(all(lam_rig[(D, (2, "1"))] == lam_rig[(D0, (2, "1"))] and lam_rig[(D, (4, "1"))] == lam_rig[(D0, (4, "1"))]
          for D in SEL), "the singlet slopes are constant on the bridge orbit")
NPW = sum(n for (a, b), n in cen.items() if a or b)
print(f"     classes on which the parity line meets a face-count singlet at some c > 0: {NPW} of 768")
check(cen == Counter({(False, False): 640, (False, True): 48, (True, False): 80}),
      "class-wide census of the singlet slopes: W4 singlet below 1 on 48 classes, W2 singlet below 1 on 80, never both, "
      "neither on 640")
sing_lines = [(0, Q5(0)), (6, Q5(1)), (2, Q5(3)), (4, Q5(Fr(2, 3)))]
sx = []
for i, a_ in enumerate(sing_lines):
    for b_ in sing_lines[i + 1:]:
        (h1, l1), (h2, l2) = hl(a_), hl(b_)
        if l1 != l2 and (h2 - h1) / (l1 - l2) > 0:
            sx.append((h2 - h1) / (l1 - l2))
check(sx == [Q5(48)], "bridge orbit: the A5-invariant sector of K_c (the four face-count lines (0,0), (0,1), (16,3), "
      "(16,2/3)) has exactly one level crossing at c > 0, at c = 48 (parity meets the U_h-support singlet)")
cvals = Counter()
for D in classes:
    for kr in ((2, "1"), (4, "1")):
        lam = lam_rig[(D, kr)]
        if lam < 1:
            cvals[(kr[0], 16 / (1 - lam))] += 1
print("     class-wide singlet-sector crossings (Walsh block of the singlet, c*): classes", dict(sorted(cvals.items())))
check(sum(cvals.values()) == NPW == 128 and cvals[(4, Fr(48))] >= 8,
      "class-wide: the A5-invariant sector has exactly one crossing at c > 0 on 128 classes (none on 640); c* = 48 occurs "
      "on the bridge orbit")

if NEG:
    check(LINES[L(2, Fr(29, 15))]["rigid"], "NEGATIVE CONTROL: asserts the soft line (16, 29/15) is rigid (false; must exit 1)")
print(f"\nALL {NCHK} CHECKS PASSED in {time.time() - T0:.1f} s (sandbox or CI; exact integer/rational/Q(sqrt5) arithmetic)")
