#!/usr/bin/env python3
"""Certificate for s2.gate_a_source_direction_range.  Exits non-zero on failure and prints what it proved.

Question (s2 RESUME HERE step 1; LEAD DIRECTIVE 2026-12-06 08:20): what is the exact range of the source direction
||h5|| / ||h3|| over Q56's cochain source map  h_s(z_j) = P_s [ (C Plinear v(z_j))^2 ]  (elementwise square)?

Answer proved here (exact, Q(sqrt5)):
  * Parity split.  Write the vertex source x = Plinear v in V8 = 3 (+) 5 (dipole + quadrupole harmonics on the 12
    icosahedron vertices).  Then EXACTLY
        h3(x) = 2 B(x3, x5)      (dipole x quadrupole cross term only),
        h5(x) = S(x5)            (quadrupole^2 only),
    because central inversion is -1 on 4_3, +1 on 4_5, -1 on dipoles, +1 on quadrupoles, and Sym^2(3) has no A5 4.
  * Range.  ||h5||/||h3|| takes every value in [0, +inf] on real static sources, both ends attained:
        +inf  on every pure-quadrupole source with S(x5) != 0  (e.g. x = xy),
        0     on (dipole) + (zonal quadrupole about a 5-fold axis), since S vanishes on all six 5-fold zonals,
        (0, inf) along x(t) = t x3 + x5: h3 scales by t, h5 does not, so the ratio is rho(1)/|t|.
    So the supremum of the pencil question is +inf: no bound on the source direction exists.
  * Corollary (with the closed forms of s2.gate_a_static_mode_orbits, Lemma 1): for T in {Q, P_sigma1} every one of
    the 12 elements of the minimal-static-energy path (k = 0, 11, 1, 10, 2, 9, 3, 8, 4, 7, 5, 6) is the strict
    preferred element at some real static cochain source; at every pure-quadrupole source it is iT (k = 6).

--negative-control adds the false claim "the pure quadrupole xy has a P3 source" and must exit 1.
"""
from __future__ import annotations

import os
import sys
import time
from fractions import Fraction as Fr
from itertools import combinations, product

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, ROOT)

import numpy as np  # noqa: E402
from flint import arb, ctx, fmpq, fmpq_mat  # noqa: E402

from cathedral_engine.fields import Q5  # noqa: E402

NEG = "--negative-control" in sys.argv
T0 = time.time()
N_CHECKS = 0


def check(cond, msg):
    global N_CHECKS
    N_CHECKS += 1
    if not cond:
        print(f"FAIL: {msg}")
        sys.exit(1)


def say(msg):
    print(msg, flush=True)


# ============================================================================================ Part A: exact geometry
say("Part A - exact icosahedron, face incidence C, hidden projectors P3, P5 (rational), in the native vertex order")
PHI = Q5(Fr(1, 2), Fr(1, 2))
check(PHI * PHI - PHI - 1 == 0, "phi^2 = phi + 1")
# native order (cathedral_constructed_joint_dynamics_2026_11_07.py, verts['icosahedron'])
VERTS = ([(Q5(0), Q5(a), b * PHI) for a, b in product((-1, 1), repeat=2)]
         + [(Q5(a), b * PHI, Q5(0)) for a, b in product((-1, 1), repeat=2)]
         + [(a * PHI, Q5(0), Q5(b)) for a, b in product((-1, 1), repeat=2)])
NV = len(VERTS)
check(NV == 12, "12 vertices")


def dot(u, w):
    return u[0] * w[0] + u[1] * w[1] + u[2] * w[2]


def sub(u, w):
    return (u[0] - w[0], u[1] - w[1], u[2] - w[2])


R2 = dot(VERTS[0], VERTS[0])
check(all(dot(v, v) == R2 for v in VERTS), "all vertices on one sphere")
ADJ = {(i, j) for i in range(NV) for j in range(NV) if i != j and dot(sub(VERTS[i], VERTS[j]), sub(VERTS[i], VERTS[j])) == 4}
check(len(ADJ) == 60, "30 edges of length 2")
FACES = sorted(tuple(sorted(t)) for t in combinations(range(NV), 3)
               if (t[0], t[1]) in ADJ and (t[0], t[2]) in ADJ and (t[1], t[2]) in ADJ)
NF = len(FACES)
check(NF == 20, "20 triangular faces")
C = [[1 if i in f else 0 for i in range(NV)] for f in FACES]           # 20 x 12, native C[k, f] = 1
CQ = fmpq_mat(NF, NV, [C[k][i] for k in range(NF) for i in range(NV)])
CTC = CQ.transpose() * CQ
check(CTC.rank() == NV, "C^T C invertible")
PH = fmpq_mat(NF, NF, [int(k == l) for k in range(NF) for l in range(NF)]) - CQ * CTC.inv() * CQ.transpose()
FADJ = fmpq_mat(NF, NF, [int(k != l and len(set(FACES[k]) & set(FACES[l])) == 2) for k in range(NF) for l in range(NF)])
I20 = fmpq_mat(NF, NF, [int(k == l) for k in range(NF) for l in range(NF)])
LFACE = 3 * I20 - FADJ
P3 = PH * (5 * I20 - LFACE) / 2
P5 = PH * (LFACE - 3 * I20) / 2


def trace(M):
    return sum(M[i, i] for i in range(M.nrows()))


check(P3 * P3 == P3 and P5 * P5 == P5 and P3 * P5 == 0 * P3, "P3, P5 orthogonal idempotents (exact)")
check(P3.transpose() == P3 and P5.transpose() == P5, "P3, P5 symmetric")
check(trace(P3) == 4 and trace(P5) == 4 and P3 + P5 == PH, "tr P3 = tr P5 = 4 and P3 + P5 = Ph (the hidden 8)")
check(LFACE * P3 == 3 * P3 and LFACE * P5 == 5 * P5, "L_face = 3 on im P3 (4_3), = 5 on im P5 (4_5)")

# vertex functions: dipoles (l = 1) and quadrupoles (l = 2); V8 = their span = im Plinear (Part D cross-check)
X, Y, Z = ([v[c] for v in VERTS] for c in range(3))
DIP = {"x": X, "y": Y, "z": Z}
QUAD = {"x2-y2": [a * a - b * b for a, b in zip(X, Y)],
        "x2+y2-2z2": [a * a + b * b - 2 * c * c for a, b, c in zip(X, Y, Z)],
        "xy": [a * b for a, b in zip(X, Y)], "xz": [a * c for a, c in zip(X, Z)], "yz": [b * c for b, c in zip(Y, Z)]}


def rank_q5(rows):
    """Exact rank over Q(sqrt5) by Gaussian elimination."""
    M = [list(r) for r in rows]
    rk, ncol = 0, len(M[0])
    for c in range(ncol):
        piv = next((i for i in range(rk, len(M)) if not M[i][c].is_zero()), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = 1 / M[rk][c]
        for i in range(len(M)):
            if i != rk and not M[i][c].is_zero():
                f = M[i][c] * inv
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk


BASIS = list(DIP.values()) + list(QUAD.values())
check(rank_q5([[BASIS[j][i] for j in range(8)] for i in range(NV)]) == 8, "the 3 dipoles and 5 quadrupoles are independent: dim V8 = 8 (exact)")

# ================================================================================ Part B: the source map, exactly
say("Part B - the bilinear source H_s(u, w) = P_s[(Cu) o (Cw)], s = 3, 5, exactly in Q(sqrt5)")


def cvec(u):
    return [sum((u[i] for i in range(NV) if C[k][i]), Q5(0)) for k in range(NF)]


def apply_rat(P, vec):
    """P (rational 20x20) times a Q(sqrt5) 20-vector."""
    A = fmpq_mat(NF, 1, [fmpq(q.a.numerator, q.a.denominator) for q in vec])
    B = fmpq_mat(NF, 1, [fmpq(q.b.numerator, q.b.denominator) for q in vec])
    PA, PB = P * A, P * B
    return [Q5(Fr(int(PA[k, 0].p), int(PA[k, 0].q)), Fr(int(PB[k, 0].p), int(PB[k, 0].q))) for k in range(NF)]


def H(P, u, w):
    cu, cw = cvec(u), cvec(w)
    return apply_rat(P, [a * b for a, b in zip(cu, cw)])


def is0(vec):
    return all(q.is_zero() for q in vec)


def nrm2(vec):
    return sum((q * q for q in vec), Q5(0))


def comb(coeffs, funcs):
    out = [Q5(0)] * NV
    for c, f in zip(coeffs, funcs):
        out = [o + c * fi for o, fi in zip(out, f)]
    return out


dips, quads = list(DIP.items()), list(QUAD.items())
B1 = [(a, b) for (a, _), (b, _) in combinations(dips, 2)] + [(a, a) for a, _ in dips]
check(all(is0(H(P3, DIP[a], DIP[b])) for a, b in B1), "H3(dipole, dipole) = 0 for all 6 pairs")
check(all(is0(H(P5, DIP[a], DIP[b])) for a, b in B1), "H5(dipole, dipole) = 0 for all 6 pairs (Sym^2 3 = 1 + 5 has no 4)")
Q2 = [(a, b) for (a, _), (b, _) in combinations(quads, 2)] + [(a, a) for a, _ in quads]
check(all(is0(H(P3, QUAD[a], QUAD[b])) for a, b in Q2), "H3(quadrupole, quadrupole) = 0 for all 15 pairs")
check(all(is0(H(P5, DIP[a], QUAD[b])) for a, _ in dips for b, _ in quads), "H5(dipole, quadrupole) = 0 for all 15 pairs")
cross3 = {(a, b): H(P3, DIP[a], QUAD[b]) for a, _ in dips for b, _ in quads}
sq5 = {(a, b): H(P5, QUAD[a], QUAD[b]) for a, b in Q2}
check(sum(not is0(v) for v in cross3.values()) > 0 and sum(not is0(v) for v in sq5.values()) > 0,
      "B: 3 x 5 -> 4_3 and S: Sym^2 5 -> 4_5 are both non-zero maps")
say(f"  non-zero H3(dipole, quadrupole) entries: {sum(not is0(v) for v in cross3.values())}/15;"
    f" non-zero H5(quadrupole, quadrupole): {sum(not is0(v) for v in sq5.values())}/15")
say("  => for x = x3 + x5:  h3(x) = 2 B(x3, x5),  h5(x) = S(x5)  exactly (polarisation of the four vanishing blocks)")

# mechanism: central inversion
say("  mechanism: central inversion iota (vertex permutation) and the induced face permutation")
INV_V = [VERTS.index(tuple(-c for c in v)) for v in VERTS]
INV_F = [FACES.index(tuple(sorted(INV_V[i] for i in f))) for f in FACES]
PIF = fmpq_mat(NF, NF, [int(INV_F[k] == l) for k in range(NF) for l in range(NF)])     # (Pi f)_k = f_{iota(k)}
check(all(DIP[a][INV_V[i]] == -DIP[a][i] for a in DIP for i in range(NV)), "dipoles are inversion-odd")
check(all(QUAD[a][INV_V[i]] == QUAD[a][i] for a in QUAD for i in range(NV)), "quadrupoles are inversion-even")
check(all(C[INV_F[k]][INV_V[i]] == C[k][i] for k in range(NF) for i in range(NV)), "C intertwines the two inversions")
check(P3 * PIF == -1 * P3 and P5 * PIF == P5, "inversion = -1 on 4_3 and +1 on 4_5 (hidden-parity note, statement 1)")

# ---- the two ends of the range, attained
say("  sup: a pure-quadrupole source has h3 = 0 and h5 != 0")
xinf = QUAD["xy"]
h3i, h5i = H(P3, xinf, xinf), H(P5, xinf, xinf)
if NEG:
    check(not is0(h3i), "NEGATIVE CONTROL (false): the pure quadrupole xy has a P3 source")
check(is0(h3i) and nrm2(h5i) > 0, "x = xy: h3 = 0, ||h5||^2 > 0  =>  ||h5||/||h3|| = +inf is attained")
say(f"    x = xy: ||h3||^2 = 0, ||h5||^2 = {nrm2(h5i)}")

say("  inf: S vanishes on the zonal quadrupole of every 5-fold axis; add a dipole")


def zonal(n):
    nn = dot(n, n)
    return [3 * dot(n, v) * dot(n, v) - nn * dot(v, v) for v in VERTS]


# zonal functions are quadrupoles: express in the basis exactly (traceless form 3 n n^T - |n|^2 I)
def zonal_coeffs(n):
    nn = dot(n, n)
    d = [3 * n[i] * n[i] - nn for i in range(3)]
    beta = -d[2] / 2
    alpha = d[0] - beta
    return [alpha, beta, 6 * n[0] * n[1], 6 * n[0] * n[2], 6 * n[1] * n[2]]


AXES5 = [VERTS[i] for i in range(NV) if i < INV_V[i]]                                         # 6 vertex axes
AXES3 = [tuple(sum((VERTS[i][c] for i in f), Q5(0)) for c in range(3)) for f in FACES]
AXES3 = [a for k, a in enumerate(AXES3) if k < INV_F[k]]                                     # 10 face axes
EDGES = sorted({tuple(sorted(e)) for e in ADJ})
AXES2 = [tuple(VERTS[i][c] + VERTS[j][c] for c in range(3)) for i, j in EDGES]
AXES2 = [a for a in AXES2 if AXES2.index(tuple(-c for c in a)) > AXES2.index(a)]             # 15 edge axes
check((len(AXES5), len(AXES3), len(AXES2)) == (6, 10, 15), "6 five-fold, 10 three-fold, 15 two-fold axes")
for n in AXES5 + AXES3 + AXES2:
    check(zonal(n) == comb(zonal_coeffs(n), list(QUAD.values())), "zonal quadrupole lies in span(quadrupoles)")
S5 = [is0(H(P5, zonal(n), zonal(n))) for n in AXES5]
S3 = [is0(H(P5, zonal(n), zonal(n))) for n in AXES3]
S2 = [is0(H(P5, zonal(n), zonal(n))) for n in AXES2]
check(all(S5), "S(Z_n) = 0 for all 6 five-fold zonal quadrupoles (they are D5-fixed and 4 has no D5-fixed vector)")
check(not any(S3) and not any(S2), "S(Z_n) != 0 for all 10 three-fold and all 15 two-fold zonal quadrupoles")
Z5 = zonal(AXES5[0])
x0 = [a + b for a, b in zip(DIP["x"], Z5)]
h30, h50 = H(P3, x0, x0), H(P5, x0, x0)
check(is0(h50) and nrm2(h30) > 0, "x = (dipole x) + Z_5: h5 = 0, ||h3||^2 > 0  =>  ||h5||/||h3|| = 0 is attained")
say(f"    x = x + Z5(axis {AXES5[0]}): ||h5||^2 = 0, ||h3||^2 = {nrm2(h30)}")

say("  interior: along x(t) = t x3 + x5 the ratio is rho(1)/|t|")
XW3 = comb([1, 1, 1], list(DIP.values()))
XW5 = comb([1, 0, 1, 0, 0], list(QUAD.values()))
h3w, h5w = H(P3, comb([1, 1], [XW3, XW5]), comb([1, 1], [XW3, XW5])), H(P5, comb([1, 1], [XW3, XW5]), comb([1, 1], [XW3, XW5]))
RHO2_W = nrm2(h5w) / nrm2(h3w)
check(nrm2(h3w) > 0 and nrm2(h5w) > 0, "witness x_w = (x+y+z) + (x2-y2) + xy has h3 != 0 and h5 != 0")
for t in (Fr(2), Fr(-3), Fr(1, 7)):
    xt = comb([t, 1], [XW3, XW5])
    h3t, h5t = H(P3, xt, xt), H(P5, xt, xt)
    check(h3t == [Q5(t) * q for q in h3w] and h5t == h5w, f"h3(t x3 + x5) = t h3(x3 + x5) and h5 unchanged, t = {t}")
    check(nrm2(h5t) / nrm2(h3t) == RHO2_W / (t * t), f"ratio^2 at t = {t} is rho_w^2 / t^2 exactly")
say(f"    rho_w^2 = ||h5||^2/||h3||^2 at t = 1: {RHO2_W}  (= {float(RHO2_W):.6f})")
say("  THEOREM: over real static cochain sources, ||h5||/||h3|| takes every value in [0, +inf]; sup = +inf, inf = 0,")
say("           both attained.  The extreme generalised eigenvalues of the pencil are 0 and +inf on the actual image.")

# =============================================== Part C: corollary for the fixed-mode T question (arb, 200 bits)
say("Part C - corollary: minimal static energy is not a source-independent T-selector on Q56's source map")
ctx.prec = 200
PI = arb.pi()
R2a = (PI / arb(1).exp()) ** 2
PHIa = (1 + arb(5).sqrt()) / 2
TH = 2 * PI / PHIa ** 2
NT = 24
COS = [(2 * TH + PI * k / 12).cos() for k in range(NT)]
SIN = [(2 * TH + PI * k / 12).sin() for k in range(NT)]
DELTA = arb(3) / 20 - 80 * PI / (1053 * PHIa)
check(abs(float(DELTA.mid()) - 0.002489189840420393) < 1e-15, "archived Delta = 3/20 - 80 pi/(1053 phi) from the frozen inputs")
# closed forms: s2.gate_a_static_mode_orbits, Lemma 1 (checked there against direct 64 x 64 inverses and exact blocks)
EXPECT = {"Q": dict(g2=Fr(2, 3), o2=Fr(1, 3), m0=Fr(3, 2), O2=Fr(9, 400), W2=Fr(-1, 16), trG3O=Fr(0)),
          "P_sigma1": dict(g2=Fr(1), o2=Fr(1, 2), m0=Fr(2), O2=Fr(0), W2=Fr(-1, 4), trG3O=Fr(0))}


def qa(f):
    return arb(f.numerator) / f.denominator


def R5(name, k):
    ex = EXPECT[name]
    return arb(4) / (16 + R2a * (1 + qa(ex["g2"]) - qa(ex["o2"]) * COS[k]))


def R3(name, k):
    ex = EXPECT[name]
    a = 18 + R2a * qa(ex["m0"])
    X2 = qa(ex["O2"]) * COS[k] ** 2 - qa(ex["W2"]) * SIN[k] ** 2
    return (4 * a + R2a * qa(ex["trG3O"]) * COS[k]) / (a * a - R2a * R2a * X2)


def strict_argmax(vals):
    best = max(range(len(vals)), key=lambda i: float(vals[i].mid()))
    ok = all(i == best or vals[best] > vals[i] for i in range(len(vals)))
    return best if ok else None


PATH = [0, 11, 1, 10, 2, 9, 3, 8, 4, 7, 5, 6]
GRID = {"Q": ["10", "20", "26", "30", "34", "37", "39.3", "41.3", "42.8", "44", "44.7", "50"],
        "P_sigma1": ["20", "40", "51", "60", "67", "73", "77.7", "81.4", "84.4", "86.5", "88", "100"]}
for name in ("Q", "P_sigma1"):
    r5 = [R5(name, k) for k in range(NT)]
    r3 = [R3(name, k) for k in range(NT)]
    check(strict_argmax(r5) == 6, f"{name}: at h3 = 0 (every pure-quadrupole source) the preferred element is iT (k = 6)")
    got = []
    for g in GRID[name]:
        rho = arb(g)
        tot = [r3[k] + DELTA ** 2 * rho ** 2 * r5[k] for k in range(NT)]
        got.append(strict_argmax(tot))
    check(got == PATH, f"{name}: the 12 grid ratios realise the 12 path elements {PATH} as strict preferred elements")
    say(f"  {name}: ratio grid {GRID[name]} -> preferred k = {got}; h3 = 0 -> k = 6")
    # explicit cochain witnesses: x_w (exact rho_w^2 in Q(sqrt5)) prefers the record's T; x = xy prefers iT
    rho2w = qa(RHO2_W.a) + qa(RHO2_W.b) * arb(5).sqrt()
    totw = [r3[k] + DELTA ** 2 * rho2w * r5[k] for k in range(NT)]
    check(strict_argmax(totw) == 0, f"{name}: the explicit source x_w = (x+y+z) + (x2-y2) + xy prefers the record's T (k = 0)")
    say(f"    explicit sources: x_w (ratio^2 = {RHO2_W}) -> k = 0, the record's T;  x = xy (h3 = 0) -> k = 6, iT")
say("  => every path element is the minimal-static-energy element of an open, non-empty set of real static sources")

# ============================================================= Part D: native cross-check (float64, unmodified prefix)
say("Part D - cross-check against the archived 7 November construction (executed verbatim up to its first test block)")
NATIVE = os.path.join(ROOT, "research_archive/2026-11-10_urt_arf_forward/forward/cathedral_constructed_joint_dynamics_2026_11_07.py")
src = open(NATIVE).read()
ns = {"__name__": "native_prefix"}
exec(compile(src[:src.index("def entropy_response")], NATIVE, "exec"), ns)
Cn, P3n, P5n, PLn = ns["C"], ns["P3"], ns["P5"], ns["Plinear"]
check(np.array_equal(Cn, np.array(C, float)), "native C equals the exact C (same vertex order, same sorted faces)")
P3f = np.array([[float(P3[i, j]) for j in range(NF)] for i in range(NF)])
P5f = np.array([[float(P5[i, j]) for j in range(NF)] for i in range(NF)])
check(np.abs(P3n - P3f).max() < 1e-12 and np.abs(P5n - P5f).max() < 1e-12, "native P3, P5 equal the exact rational projectors")
Bf = np.array([[float(q) for q in f] for f in BASIS]).T                                                         # 12 x 8
check(np.linalg.matrix_rank(PLn, tol=1e-10) == 8 and np.linalg.matrix_rank(np.hstack([Bf, PLn]), tol=1e-10) == 8,
      "im Plinear = V8 = span(dipoles, quadrupoles): every x in V8 is the source of a real static cochain")
rng = np.random.default_rng(20261206)
for _ in range(4):
    v50 = rng.normal(size=50) + 1j * rng.normal(size=50)
    h3n, h5n = ns["hidden_source"](v50)
    x = PLn @ v50
    coef = np.linalg.lstsq(Bf, x, rcond=None)[0]
    x3, x5 = Bf[:, :3] @ coef[:3], Bf[:, 3:] @ coef[3:]
    hh = lambda P, u, w: P @ ((Cn @ u) * (Cn @ w))  # noqa: E731
    check(np.abs(h3n - 2 * hh(P3f, x3, x5)).max() < 1e-9 * max(1, np.abs(h3n).max()), "native h3 = 2 B(x3, x5)")
    check(np.abs(h5n - hh(P5f, x5, x5)).max() < 1e-9 * max(1, np.abs(h5n).max()), "native h5 = S(x5)")
say("  native hidden_source agrees with the parity split on 4 complex test vectors")

# ===================================================== Part E: the +-1 vertex-spin source chart (Q101/Q165), exact census
say("Part E - census of the source direction over all 4096 vertex spins s in {+-1}^12, x = Pl s (Q101/Q165 chart)")


class M5:
    """12 x 12 matrix over Q(sqrt5) as a pair of rational matrices (a + b sqrt5)."""

    def __init__(self, a, b):
        self.a, self.b = a, b

    def __mul__(self, o):
        return M5(self.a * o.a + 5 * (self.b * o.b), self.a * o.b + self.b * o.a)


I12 = fmpq_mat(NV, NV, [int(i == j) for i in range(NV) for j in range(NV)])
Z12 = 0 * I12
AV = fmpq_mat(NV, NV, [int((i, j) in ADJ) for i in range(NV) for j in range(NV)])


def shift(mu):  # A - mu I, mu = Q5
    return M5(AV - fmpq(mu.a.numerator, mu.a.denominator) * I12, -fmpq(mu.b.numerator, mu.b.denominator) * I12)


def spectral_projector(lam, others):
    P = M5(I12, Z12)
    den = Q5(1)
    for mu in others:
        P = P * shift(mu)
        den = den * (lam - mu)
    inv = 1 / den
    ia, ib = fmpq(inv.a.numerator, inv.a.denominator), fmpq(inv.b.numerator, inv.b.denominator)
    return M5(ia * P.a + 5 * ib * P.b, ia * P.b + ib * P.a)


S5Q = Q5(0, 1)
P_DIP = spectral_projector(S5Q, [Q5(5), Q5(-1), -S5Q])          # eigenvalue sqrt5 of the vertex adjacency: l = 1
P_QUA = spectral_projector(Q5(-1), [Q5(5), S5Q, -S5Q])          # eigenvalue -1: l = 2
PL = M5(P_DIP.a + P_QUA.a, P_DIP.b + P_QUA.b)
check(P_QUA.b == Z12, "the quadrupole projector is rational: (A - 5)(A^2 - 5)/24")
PLsq = PL * PL
check(PLsq.a == PL.a and PLsq.b == PL.b, "Pl = P_sqrt5 + P_-1 is idempotent")
check(trace(PL.a) == 8 and trace(PL.b) == 0 and PL.a.transpose() == PL.a and PL.b.transpose() == PL.b,
      "Pl is symmetric with trace 8: the orthogonal projector onto V8")
for f in BASIS:
    fa = fmpq_mat(NV, 1, [fmpq(q.a.numerator, q.a.denominator) for q in f])
    fb = fmpq_mat(NV, 1, [fmpq(q.b.numerator, q.b.denominator) for q in f])
    check(PL.a * fa + 5 * (PL.b * fb) == fa and PL.a * fb + PL.b * fa == fb, "Pl fixes every dipole and quadrupole: Pl = projector onto V8")
census = {}
n_zero = n_inf = 0
even_h_nonzero = inf_even = 0
even_h_zero = []
for bits in range(1 << (NV - 1)):                                   # s and -s give the same h: fix s_0 = +1
    sl = [1] + [1 - 2 * ((bits >> i) & 1) for i in range(NV - 1)]
    s = fmpq_mat(NV, 1, sl)
    even = all(sl[INV_V[i]] == sl[i] for i in range(NV))
    xa, xb = PL.a * s, PL.b * s
    x = [Q5(Fr(int(xa[i, 0].p), int(xa[i, 0].q)), Fr(int(xb[i, 0].p), int(xb[i, 0].q))) for i in range(NV)]
    n3, n5 = nrm2(H(P3, x, x)), nrm2(H(P5, x, x))
    if even and not (n3.is_zero() and n5.is_zero()):
        even_h_nonzero += 1
    if even and n3.is_zero() and n5.is_zero():
        even_h_zero.append(tuple(sl))
    if n3.is_zero() and n5.is_zero():
        n_zero += 1
    elif n3.is_zero():
        n_inf += 1
        inf_even += int(even)
    else:
        key = n5 / n3
        census[key] = census.get(key, 0) + 1
check(inf_even == n_inf == even_h_nonzero == 25,
      "ratio = inf on a spin class  <=>  the spin is inversion-even with h != 0 (25 of the 32 even classes)")
vals = sorted(census)
say(f"  2048 spin classes (s ~ -s): h = 0 on {n_zero}; h3 = 0 != h5 (ratio = inf) on {n_inf}; "
    f"{len(vals)} distinct finite ratio^2 values on the remaining {sum(census.values())}")
check(n_zero + n_inf + sum(census.values()) == 2048, "census complete")
check(n_inf > 0, "some spin sources have h3 = 0 != h5: the spin chart does not bound the ratio")
big = [v for v in vals if v > Q5(Fr(16600, 1000)) ** 2]
say(f"  finite ratio^2 values: min {vals[0]} (= {float(vals[0]):.6f}), max {vals[-1]} (= {float(vals[-1]):.6f});"
    f" classes with finite ratio > 16.6: {sum(census[v] for v in big)}")
for v in vals:
    say(f"    ratio^2 = {v}  (= {float(v):.6f}):  {census[v]} classes")
check(vals[-1] == Q5(Fr(245, 87), Fr(70, 87)) and not big, "max finite spin ratio^2 = 245/87 + 70 sqrt5/87 < 16.6^2")
check(vals[-1] == Q5(Fr(112, 15)) / Q5(Fr(112, 25), Fr(-32, 25)), "it equals Q165's E1a ratio (112/15)/(112/25 - 32 sqrt5/25)")
PAIRS_V = sorted({tuple(sorted((i, INV_V[i]))) for i in range(NV)})


def axis_pair_spin(p):  # +1 on the pair, -1 elsewhere, normalised to s_0 = +1
    sl = [1 if i in p else -1 for i in range(NV)]
    return tuple(sl) if sl[0] == 1 else tuple(-q for q in sl)


check(sorted(even_h_zero) == sorted([tuple([1] * NV)] + [axis_pair_spin(p) for p in PAIRS_V]),
      "the 7 even spin classes with h = 0 are the constant spin and the six 5-fold axis-pair spins")
# preferred element for every spin class (Q and P_sigma1), rigorous: k = 0 for 0 < ratio, tie {0, 12} at ratio 0
for name in ("Q", "P_sigma1"):
    r5 = [R5(name, k) for k in range(NT)]
    r3 = [R3(name, k) for k in range(NT)]
    for v in vals:
        if v.is_zero():
            others = [k for k in range(NT) if k not in (0, 12)]
            check(r3[0].overlaps(r3[12]) and abs(float((r3[0] - r3[12]).mid())) < 1e-50
                  and all(r3[0] > r3[k] and r3[12] > r3[k] for k in others),
                  f"{name}: ratio 0 (pure 4_3 source) -> preferred set is the tie {{T, -T}}")
            continue
        rho2 = qa(v.a) + qa(v.b) * arb(5).sqrt()
        tot = [r3[k] + DELTA ** 2 * rho2 * r5[k] for k in range(NT)]
        check(strict_argmax(tot) == 0, f"{name}: spin ratio^2 = {v} -> the record's T strictly")
n_pos = sum(census[v] for v in vals if not v.is_zero())
say(f"  minimal static energy on spin sources (Q and P_sigma1): record's T strictly on {n_pos} classes, tie {{T, -T}} on"
    f" {census.get(Q5(0), 0)} (pure 4_3), iT on {n_inf} (inversion-even spins), no source on {n_zero}")

say(f"PASS: {N_CHECKS} checks in {time.time() - T0:.1f} s. ||h5||/||h3|| ranges over all of [0, +inf] on Q56's source map"
    " (exact); the fixed-mode T question has no source-independent answer under minimal static energy.")
sys.exit(0)
