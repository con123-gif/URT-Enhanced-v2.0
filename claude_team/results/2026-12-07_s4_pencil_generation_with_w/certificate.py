#!/usr/bin/env python3
"""Certificate for s4.pencil_generation_with_w (P4.3 / acceptance (c)): what the native pencil N_tau = N_P + tau N_Q
generates together with the face Hodge W (and with the colour algebra g3'), and which registry gauge algebras lie in it.

Part A  re-execute s4.pencil_jump_algebras (exact native objects: N_P, N_Q, W, P, block and isotypic projectors) and
        rebuild the transported adjoints g3 (on 3 + 5 = iota3 + E9:5) and g3' (on 3' + 5 = O7:3' + E9:5) and the
        su(2) maps f1, f2, f3 exactly as in s4.a5_stable_su3_census.
Part P  parity obstruction: every N_tau(x) commutes with the face inversion P; P W P = -W; P fixes only a 3-dim
        so(3) of g3 and of g3'. Hence no set of P-even operators (no pencil member, no union of them) generates an
        algebra containing W, g3 or g3'.
Part G  Lie{N_tau(R^3), W} exactly at six controls (0, oo, 1, 2, phi, -1) and at the three jumps (-phi, -1/phi, 1/phi):
        mod-p lower bounds meeting exact block upper bounds S(tau); Lie{N_tau(R^3), g3'} at the controls.
Part M  membership of W, f1, f2, f3, g3, g3' in each generated algebra (exact linear tests against S(tau)).
Part D  the algebra d of the -1/phi jump (s4.pencil_jump_algebras) is exactly the rotation so(3) of the mirror colour g3.

Exactness: Q(sqrt5) matrices are pairs of python-flint fmpq_mat. Generated dimensions are mod-(1000039, sqrt5 - s)
lower bounds, each matched by the exact dimension of an explicit subalgebra S(tau) that contains every generator.
"""
import runpy
import sys
import time
from pathlib import Path

T0 = time.time()
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
g = runpy.run_path(str(REPO / "claude_team/results/2026-12-07_s4_pencil_jump_algebras/certificate.py"))
(KM, Q5, Fr, krank, br, kinv, permute, permute_rows, closure_modp, comp, mu_of) = (
    g[k] for k in ("KM", "Q5", "Fr", "krank", "br", "kinv", "permute", "permute_rows", "closure_modp", "comp", "mu_of"))
(NP, NQ, W, Ph, Pc, P1, Pi3, PE, PO, E4, E5, O4, O3p, ID20, PHI, ROTS, FPERM, CENT, V, O1m, pencil) = (
    g[k] for k in ("NP", "NQ", "W", "Ph", "Pc", "P1", "Pi3", "PE", "PO", "E4", "E5", "O4", "O3p", "ID20", "PHI",
                   "ROTS", "FPERM", "CENT", "V", "O1m", "pencil"))
print(f"[{time.time() - T0:.1f}s] Part A: s4.pencil_jump_algebras re-executed (PASS above); its exact objects reused")

CHECKS = []


def ok(cond, msg):
    if not cond:
        raise SystemExit("FAIL: " + msg)
    CHECKS.append(msg)


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


# ============================================================================ Part A2: g3, g3' (census construction)
def mat3(f):
    return [[Fr(f(i, j)) for j in range(3)] for i in range(3)]


HAT = [mat3(lambda i, j, a=a: (1 if (i, j) == ((a + 2) % 3, (a + 1) % 3) else -1 if (i, j) == ((a + 1) % 3, (a + 2) % 3) else 0))
       for a in range(3)]
SYM = [mat3(lambda i, j: int((i, j) in ((0, 1), (1, 0)))), mat3(lambda i, j: int((i, j) in ((0, 2), (2, 0)))),
       mat3(lambda i, j: int((i, j) in ((1, 2), (2, 1)))), mat3(lambda i, j: (i == j == 0) - (i == j == 1)),
       mat3(lambda i, j: (i == j == 1) - (i == j == 2))]


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def msub(a, b):
    return [[a[i][j] - b[i][j] for j in range(3)] for i in range(3)]


def mcom(a, b):
    return msub(mm(a, b), mm(b, a))


def coords(A, S):
    return [A[2][1], A[0][2], A[1][0], S[0][1], S[0][2], S[1][2], S[0][0], -S[2][2]]


Z3 = [[Fr(0)] * 3 for _ in range(3)]
BASIS8 = [(h, Z3) for h in HAT] + [(Z3, s) for s in SYM]
ok(all(coords(A, S) == [Fr(int(i == k)) for i in range(8)] for k, (A, S) in enumerate(BASIS8)),
   "A1: model su(3) = so(3) + Sym^2_0(R^3): coordinate map inverts the basis")
AD = []
for (A, S) in BASIS8:
    cols = [coords(msub(mcom(A, A2), mcom(S, S2)), msub(mcom(A, S2), mcom(A2, S))) for (A2, S2) in BASIS8]
    AD.append([[cols[j][i] for j in range(8)] for i in range(8)])


def build_g(points):
    E3 = KM.of([[Q5.coerce(x) for x in p] for p in points])
    E5_ = KM.of([[sum((Q5.coerce(p[i]) * S[i][j] * Q5.coerce(p[j]) for i in range(3) for j in range(3)), Q5(0))
                  for S in SYM] for p in points])
    G3, G5 = E3.T() * E3, E5_.T() * E5_
    E3p, E5p = kinv(G3) * E3.T(), kinv(G5) * E5_.T()

    def blk(M, r0, r1, c0, c1):
        return KM.of([[M[i][j] for j in range(c0, c1)] for i in range(r0, r1)])
    rot = [E3 * blk(AD[k], 0, 3, 0, 3) * E3p + E5_ * blk(AD[k], 3, 8, 3, 8) * E5p for k in range(3)]
    parts = [(E3 * blk(AD[k], 0, 3, 3, 8) * E5p, E5_ * blk(AD[k], 3, 8, 0, 3) * E3p) for k in range(3, 8)]
    X, Y = parts[0]
    XT = X.T()
    t = None
    for i in range(20):
        for j in range(20):
            y = Y.entry(i, j)
            if not y.is_zero():
                t = -XT.entry(i, j) * Q5(y.a / y.norm(), -y.b / y.norm())
                break
        if t is not None:
            break
    ok(t is not None and t > 0, "A2: relative scale t = lambda^2 > 0 (antisymmetric transport)")
    return rot, rot + [X + Y * t for X, Y in parts], E3


G3ROT, G3, E3f = build_g(CENT)
G3pROT, G3p = [X.conj() for X in G3ROT], [X.conj() for X in G3]
for nm, L in (("g3", G3), ("g3'", G3p)):
    ok(all((X + X.T()).zero() for X in L) and krank([X.vec() for X in L]) == 8, f"A3[{nm}]: 8 independent elements of so(20)")
    brs = [br(L[i], L[j]).vec() for i in range(8) for j in range(i + 1, 8)]
    ok(krank([X.vec() for X in L] + brs) == 8 and krank(brs) == 8, f"A4[{nm}]: closed and perfect (compact su(3))")
    ok(all((X * P1).zero() for X in L), f"A5[{nm}]: kills the constants")
ok(all((X * Pi3).zero() for X in G3p) and all((X * O3p).zero() for X in G3),
   "A6: g3' kills iota3 (the face 3) and g3 kills O7:3' (the face 3'); E3f spans iota3")
ok(all(((X * (E4 + O4)).zero()) for X in G3 + G3p), "A7: g3 and g3' kill the hidden 8 = E9:4 + O7:4")
ok(all(((X * (Pi3 + E5) - X).zero() and ((Pi3 + E5) * X - X).zero()) for X in G3),
   "A8: g3 is supported on iota3 + E9:5 (3 + 5)")
ok(all(((X * (O3p + E5) - X).zero() and ((O3p + E5) * X - X).zero()) for X in G3p),
   "A9: g3' is supported on O7:3' + E9:5 (3' + 5)")
E3fp = kinv(E3f.T() * E3f) * E3f.T()
ONE = KM.of([[1] for _ in range(20)])


def hat(x):
    return KM.of([[0, -x[2], x[1]], [x[2], 0, -x[0]], [-x[1], x[0], 0]])


def f1(x):
    return E3f * hat(x) * E3fp


def f2(x):
    u = E3f * KM.of([[xi] for xi in x])
    return u * ONE.T() - ONE * u.T()


def f3(x):
    Xx = None
    for k in range(12):
        term = O1m[k] * dot(V[k], x)
        Xx = term if Xx is None else Xx + term
    Z = Ph * Xx * Ph
    return (Z - W * Z * W * Q5(Fr(1, 15))) * Q5(Fr(1, 2))


EB = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
F1, F2, F3 = [f1(e) for e in EB], [f2(e) for e in EB], [f3(e) for e in EB]
ok(all(br(X, Y).zero() for X in F1 + F2 + F3 for Y in G3p + [W]) and krank([X.vec() for X in F1 + F2 + F3]) == 9,
   "A10: f1, f2, f3 commute with g3' and W and are independent (the census Hom_A5(3, z))")

# ============================================================================ Part P: the parity obstruction
for nm, L in (("N_P", NP), ("N_Q", NQ)):
    ok(all((Pc(X) - X).zero() for X in L), f"P1[{nm}]: P {nm}(e_j) P = {nm}(e_j): every pencil member N_tau(x) is P-even")
ok((Pc(W) + W).zero() and not W.zero(), "P2: P W P = -W != 0: W is P-odd, so W is not in the P-commutant so(20)^P")
for nm, L in (("g3", G3), ("g3'", G3p)):
    plus = [(X + Pc(X)) for X in L]
    minus = [(X - Pc(X)) for X in L]
    ok(krank([X.vec() for X in L] + [Pc(X).vec() for X in L]) == 8, f"P3[{nm}]: P {nm} P = {nm} (I_h-stable as a set)")
    ok(krank([X.vec() for X in plus]) == 3 and krank([X.vec() for X in minus]) == 5,
       f"P4[{nm}]: P acts on {nm} with fixed space of dim 3 and (-1)-space of dim 5: {nm} is NOT in so(20)^P")
ok(krank([X.vec() for X in G3ROT] + [(X + Pc(X)).vec() for X in G3]) == 3,
   "P5: the P-fixed part of g3 is exactly its rotation so(3) (the outer AI involution of su(3))")
print(f"[{time.time() - T0:.1f}s] Part P done")

# ============================================================================ Part G: Lie{N_tau, W} exactly
SO_DIM = {k: k * (k - 1) // 2 for k in range(21)}
Pv1, Pv2 = E4 + PO, E5 + Pi3          # the -1/phi split V1 = E9:4 + O7 (11), V2 = E9:5 + iota3 (8)
Dm = [comp(pencil(Q5(1) - PHI), E5)[j] + comp(pencil(Q5(1) - PHI), Pi3)[j] for j in range(3)]


def in_S(X, kind):
    """exact membership in the explicit subalgebra S(kind) (a stabiliser of subspaces; see RESULT.md)."""
    if not (X + X.T()).zero() or not (X * P1).zero():
        return False
    if kind == "generic":        # so(iota3) + so(E9 + O7)
        return (X * Pi3 - Pi3 * X).zero()
    if kind == "-phi":           # so(E9 + O7)
        return (X * Pi3).zero()
    if kind == "1/phi":          # so(iota3) + so(E9 + O7:4)
        return (X * Pi3 - Pi3 * X).zero() and (X * O3p).zero()
    if kind == "-1/phi":         # so(V1) + d (d acting on V2)
        if not (X * Pv1 - Pv1 * X).zero():
            return False
        Y = Pv2 * X * Pv2
        return krank([Z.vec() for Z in Dm] + [Y.vec()]) == 3
    raise ValueError(kind)


S_DIM = {"generic": SO_DIM[3] + SO_DIM[16], "-phi": SO_DIM[16], "1/phi": SO_DIM[3] + SO_DIM[13],
         "-1/phi": SO_DIM[11] + 3}
ok(mu_of(Dm) is not None, "G0: d = span D(R^3) (the E9:5 + iota3 piece of N_-1/phi) is a 3-dim Lie algebra, so S(-1/phi) "
                          "= so(V1) + d is a subalgebra of dimension 55 + 3 = 58")
CTRLS = {"0": Q5(0), "inf": "inf", "1": Q5(1), "2": Q5(2), "phi": PHI, "-1": Q5(-1)}
JUMPS = {"-phi": -PHI, "-1/phi": Q5(1) - PHI, "1/phi": PHI - Q5(1)}
GEN = {}
for nm, t in list(CTRLS.items()) + list(JUMPS.items()):
    kind = nm if nm in JUMPS else "generic"
    gens = pencil(t) + [W]
    ok(all(in_S(X, kind) for X in gens),
       f"G1[{nm}]: N_tau(e_j) and W lie in S({kind}) (exact), so Lie{{N_tau, W}} <= S, dim S = {S_DIM[kind]}")
    d = len(closure_modp(gens, S_DIM[kind]))
    GEN[nm] = (kind, d)
    print(f"    tau = {nm}: dim Lie{{N_tau(R^3), W}} >= {d} (mod p); dim S({kind}) = {S_DIM[kind]}")
    ok(d == S_DIM[kind], f"G2[{nm}]: Lie{{N_tau(R^3), W}} = S({kind}) exactly (mod-p lower bound {d} = upper bound)")
for nm, t in CTRLS.items():
    gens = pencil(t) + G3p
    ok(all(in_S(X, "generic") for X in gens), f"G3[{nm}]: N_tau(e_j) and g3' lie in S(generic)")
    d = len(closure_modp(gens, 123))
    ok(d == 123, f"G4[{nm}]: Lie{{N_tau(R^3), g3'}} = so(iota3) + so(E9 + O7) (123) = Lie{{N_tau(R^3), W}} exactly; "
                 "it contains W")
print(f"[{time.time() - T0:.1f}s] Part G done")

# ============================================================================ Part M: which gauge pieces lie in it
MEM = {}
for kind in ("generic", "-phi", "-1/phi", "1/phi"):
    MEM[kind] = {"W": in_S(W, kind), "f1": all(in_S(X, kind) for X in F1),
                 "f2": any(in_S(X, kind) for X in F2), "f3": all(in_S(X, kind) for X in F3),
                 "g3": all(in_S(X, kind) for X in G3), "g3'": all(in_S(X, kind) for X in G3p)}
    print(f"    S({kind}) contains: " + ", ".join(k for k, v in MEM[kind].items() if v))
ok(MEM["generic"] == {"W": True, "f1": True, "f2": False, "f3": True, "g3": False, "g3'": True},
   "M1[generic]: Lie{N_tau, W} contains W, f1, f3 and g3', and neither g3 (it moves iota3) nor any f2(x) (it moves "
   "the constants)")
ok(not any(in_S(X, "generic") for X in F2) and not any(in_S(X, k) for X in F2 for k in MEM),
   "M2: no nonzero f2(x) lies in any S: f2(x) maps the constant vector into iota3")
ok(MEM["-phi"] == {"W": True, "f1": False, "f2": False, "f3": True, "g3": False, "g3'": True},
   "M3[-phi]: Lie{N_-phi, W} = so(E9 + O7) contains W, f3, g3' but not f1 (it kills iota3)")
ok(MEM["1/phi"] == {"W": True, "f1": True, "f2": False, "f3": True, "g3": False, "g3'": False},
   "M4[1/phi]: Lie{N_1/phi, W} = so(iota3) + so(E9 + O7:4) kills O7:3', so it contains neither g3' nor g3")
ok(MEM["-1/phi"] == {"W": True, "f1": False, "f2": False, "f3": True, "g3": False, "g3'": False},
   "M5[-1/phi]: Lie{N_-1/phi, W} = so(V1) + d contains W and f3 but not f1, g3 or g3' (g3' maps O7:3' in V1 to E9:5 in V2)")
# the 7 registry-typed su(2) of the census: x -> a f1 + b f2 + c f3 (b != 0 for exactly 4 of them)
ok(all(not in_S(F1[0] * Q5(a) + F2[0] * Q5(1) + F3[0] * Q5(c), "generic") for a in (0, 1, 2) for c in (0, 1, -1)),
   "M6: an element a f1(e1) + b f2(e1) + c f3(e1) with b != 0 is never in S(generic) (S is a subspace containing "
   "f1, f3 but no f2 direction)")

# ============================================================================ Part D: d = rotation so(3) of g3
ok(krank([X.vec() for X in Dm + G3ROT]) == 3,
   "D1: span d (the E9:5 + iota3 piece of N_-1/phi) = the rotation so(3) of the mirror colour g3 (exact rank 3): at "
   "tau = -1/phi the native pencil restricted to 3 + 5 is the principal so(3) of su(3)_{3+5}")
ok(krank([X.vec() for X in Dm + G3]) == 8 and not all(in_S(X, "-1/phi") for X in G3),
   "D2: d is a proper subalgebra of g3, and g3 itself is not in Lie{N_-1/phi, W}")

# ============================================================================ Part F: a fourth jump on O7 (exact)
# O7 block of N_tau = (r + tau) B + (tau - 1/phi) Y, B = O7:4 piece of N_Q, Y = O7 off-diagonal part of N_Q.
B = comp(NQ, O4)
Y = [O4 * X * O3p + O3p * X * O4 for X in NQ]
BP = comp(NP, O4)
YP = [O4 * X * O3p + O3p * X * O4 for X in NP]
muB = mu_of(B)
r = mu_of(BP) * muB.inverse()
ok(all((BP[j] - B[j] * r).zero() for j in range(3)), "F1: O7:4 piece of N_P = r B, r = mu_P/mu_Q")
INVPHI = PHI - Q5(1)
ok(all((YP[j] + Y[j] * INVPHI).zero() for j in range(3)), "F2: O7 off-diagonal part of N_P = -(1/phi) Y")
ok(all((O3p * X * O3p).zero() for X in NP + NQ), "F3: the O7:3' x O7:3' block of every N_tau vanishes")
ok(all((PO * X * PO - (BP[j] + YP[j]) * Q5(1)).zero() if X is NP[j] else True for j, X in enumerate(NP)),
   "F4: O7 block of N_P = r B - (1/phi) Y, so O7 block of N_tau = (r + tau) B + (tau - 1/phi) Y")
YY = br(Y[0], Y[1])
kap = None
for i in range(20):
    for j in range(20):
        if not B[2].entry(i, j).is_zero():
            kap = (O4 * YY * O4).entry(i, j) * B[2].entry(i, j).inverse()
            break
    if kap is not None:
        break
ok((O4 * YY * O4 - B[2] * kap).zero() and (O3p * YY * O3p).zero() and (O4 * YY * O3p).zero(),
   f"F5: [Y(e1), Y(e2)] = kappa B(e3), kappa = {kap} (Schur; no 3' x 3' part, no off-diagonal part)")
BY = br(B[0], Y[1]) + br(Y[0], B[1])
lam = mu_of([B[0], B[1], B[2]]) and None
for i in range(20):
    for j in range(20):
        if not Y[2].entry(i, j).is_zero():
            lam = BY.entry(i, j) * Y[2].entry(i, j).inverse()
            break
    if lam is not None:
        break
ok((BY - Y[2] * lam).zero(), f"F6: [B(e1), Y(e2)] + [Y(e1), B(e2)] = lambda Y(e3), lambda = {lam}")
ok(all((br(B[a], Y[(a + 1) % 3]) + br(Y[a], B[(a + 1) % 3]) - Y[(a + 2) % 3] * lam).zero()
       and (br(Y[a], Y[(a + 1) % 3]) - B[(a + 2) % 3] * kap).zero() for a in range(3)),
   "F7: F5 and F6 hold for all cyclic pairs (e_a, e_{a+1})")
# closure of M = aB + bY:  a^2 muB + b^2 kappa = mu a  and  a b lambda = mu b.  b != 0: mu = a lambda and
# q(tau) := kappa (tau - 1/phi)^2 - (lambda - muB)(r + tau)^2 = 0.
c2 = kap - (lam - muB)
c1 = kap * INVPHI * Q5(-2) - (lam - muB) * r * Q5(2)
c0 = kap * INVPHI * INVPHI - (lam - muB) * r * r
ok(not c2.is_zero(), "F8: q(tau) = c2 tau^2 + c1 tau + c0 has degree 2 over Q(sqrt5)")
# its norm q * conj(q) in Q[tau] vs the O7 quartic of the jump-polynomial job
n4 = c2 * c2.conj()
nq = [(c0 * c0.conj()), (c0 * c1.conj() + c1 * c0.conj()), (c0 * c2.conj() + c1 * c1.conj() + c2 * c0.conj()),
      (c1 * c2.conj() + c2 * c1.conj()), n4]
ok(all(x.b == 0 for x in nq), "F9: N(q) = q conj(q) has rational coefficients")
quart = [Fr(-20), Fr(-80), Fr(-46), Fr(-4), Fr(1)]
ok(all(Fr(x.a) / Fr(n4.a) == y for x, y in zip(nq, quart)),
   "F10: N(q) / lc = tau^4 - 4 tau^3 - 46 tau^2 - 80 tau - 20, the O7 factor found by the jump-polynomial job")
disc = c1 * c1 - c2 * c0 * Q5(4)
ok(disc > 0 and disc.conj() > 0,
   "F11: disc(q) > 0 and disc(conj q) > 0: q has two real roots (and so does conj q: all four roots of N(q) are real)")
_f = lambda x: float(Fr(x.a)) + float(Fr(x.b)) * 5 ** 0.5
_d = _f(disc) ** 0.5
print(f"    roots of q (float64 print, not a check): {(-_f(c1) - _d) / (2 * _f(c2)):.10f}, {(-_f(c1) + _d) / (2 * _f(c2)):.10f}")
# Casimir on O7 at a root of q, with b^2 = a^2 (lambda - muB)/kappa and mu = a lambda:
SB = B[0] * B[0] + B[1] * B[1] + B[2] * B[2]
SY = Y[0] * Y[0] + Y[1] * Y[1] + Y[2] * Y[2]
SX = B[0] * Y[0] + Y[0] * B[0] + B[1] * Y[1] + Y[1] * B[1] + B[2] * Y[2] + Y[2] * B[2]
ok((SB + O4 * muB * muB * Q5(Fr(3, 4))).zero() and SX.zero(), "F12: sum B_i^2 = -(3/4) muB^2 on O7:4; sum (B_i Y_i + Y_i B_i) = 0")
y4 = (O4 * SY * O4).entry(*next((i, i) for i in range(20) if not O4.entry(i, i).is_zero())) * \
    O4.entry(*next((i, i) for i in range(20) if not O4.entry(i, i).is_zero())).inverse()
y3 = (O3p * SY * O3p).entry(*next((i, i) for i in range(20) if not O3p.entry(i, i).is_zero())) * \
    O3p.entry(*next((i, i) for i in range(20) if not O3p.entry(i, i).is_zero())).inverse()
ok((SY - O4 * y4 - O3p * y3).zero(), "F13: sum Y_i^2 = y4 on O7:4 + y3 on O7:3' (Schur)")
t_ = (lam - muB) * kap.inverse()           # b^2/a^2 at a root of q
cas4 = (Q5(Fr(-3, 4)) * muB * muB + y4 * t_) * (lam * lam).inverse()
cas3 = (y3 * t_) * (lam * lam).inverse()
ok(cas4 == Q5(-12) and cas3 == Q5(-12),
   "F14: at a root of q the normalised Casimir sum (M(e_i)/mu)^2 = -12 on all of O7: spin 3, irreducible: the O7 block "
   "of N_tau is the principal so(3) of g2 (7 = spin 3 = 3' + 4)")
ok(not (r + Q5(0)).is_zero() and all(not (r + tt).is_zero() for tt in (INVPHI,)),
   "F15: a = r + tau != 0 at the roots (else b = 0 forces tau = 1/phi = -r, contradiction): mu = a lambda != 0")
print(f"    q(tau) = ({c2}) tau^2 + ({c1}) tau + ({c0}); kappa = {kap}, lambda = {lam}, muB = {muB}, r = {r}")
# Lie{N_tau, W} at the roots of q, mod a split prime (lower bound) vs S(generic) (exact upper bound: block structure)
import numpy as np  # noqa: E402
from flint import nmod_poly  # noqa: E402
from sympy import isprime, sqrt_mod  # noqa: E402


def red_at(x, p, s):
    a, b = Fr(x.a), Fr(x.b)
    return (a.numerator * pow(a.denominator, -1, p) + b.numerator * pow(b.denominator, -1, p) * s) % p


def redm(X, p, s):
    return np.array([[red_at(X.entry(i, j), p, s) for j in range(20)] for i in range(20)], dtype=np.int64)


def closure_np(S, p, cap):
    rows, queue = [], []

    def add(M):
        v = M.reshape(-1) % p
        for j, rr in rows:
            if v[j]:
                v = (v - v[j] * rr) % p
        if v.any():
            j = int(np.flatnonzero(v)[0])
            v = (v * pow(int(v[j]), p - 2, p)) % p
            rows.append((j, v)); queue.append(v.reshape(20, 20))
    for s_ in S:
        add(s_)
    while queue and len(rows) < cap + 1:
        Yq = queue.pop()
        for s_ in S:
            add((s_ @ Yq - Yq @ s_) % p)
    return len(rows)


found = 0
for p in range(1000003, 1100000, 2):
    if not (isprime(p) and p % 5 in (1, 4)):
        continue
    s = int(sqrt_mod(5, p))
    qp = nmod_poly([red_at(c0, p, s), red_at(c1, p, s), red_at(c2, p, s)], p)
    rts = [int(x) for x, _ in qp.roots()]
    if len(rts) != 2:
        continue
    NPm, NQm, Wm = [redm(X, p, s) for X in NP], [redm(X, p, s) for X in NQ], redm(W, p, s)
    for rt in rts:
        Gs = [(a_ + rt * b_) % p for a_, b_ in zip(NPm, NQm)]
        POm = redm(PO, p, s)
        dO = closure_np([((POm @ x) % p) @ POm % p for x in Gs], p, 14)   # reduce after each product (int64)
        dW = closure_np(Gs + [Wm], p, 123)
        print(f"    p = {p}, root {rt} of q mod p: dim L_O >= {dO} (exact: 3); dim Lie{{N_tau, W}} >= {dW} (S(generic) = 123)")
        ok(dO == 3 and dW == 123, f"F16[p={p}]: at the roots of q, Lie{{N_tau, W}} >= 123 mod p = dim S(generic): the "
                                  "W-extended algebra does not drop there")
    found += 1
    if found == 2:
        break
ok(found == 2, "F17: q splits mod two primes; both roots checked at each")

print(f"PASS s4.pencil_generation_with_w: {len(CHECKS)} named checks ({len(set(CHECKS))} distinct), {time.time() - T0:.1f} s")
print("  exact: every pencil member is P-even; W is P-odd; P fixes only so(3) in g3 and g3' (no P-even set generates them);")
print("  exact: controls 0, oo, 1, 2, phi, -1: Lie{N_tau, W} = Lie{N_tau, g3'} = so(iota3) + so(E9 + O7) (123),")
print("         containing W, f1, f3, g3' and not g3, not f2: the mirror colour algebra is excluded;")
print("  exact: -phi: so(E9+O7) (120, no f1); 1/phi: so(iota3)+so(E9+O7:4) (81, no g3'); -1/phi: so(V1)+d (58, no f1, no g3');")
print("  exact: d (the -1/phi jump algebra on 3 + 5) is the rotation so(3) of g3.")
