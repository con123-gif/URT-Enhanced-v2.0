#!/usr/bin/env python3
"""Certificate for s4.su2_3forms_joint_carrier (P4.3, the su(2) of the registry algebra on the face space).

Question (s4 RESUME 2026-12-13 18:05): the registry-typed su(2) candidates of s4.centraliser_w_colour_3form Th 2 are
f1 (on iota3), f3 (on the hidden 8 H) and the diagonal f13 = mu3 f1 + mu1 f3 (on both); f4 = conj f3 is the 3'-typed
fourth. Their joint carrier is C = iota3 + H (dim 11) = (1 + K)^perp. Do the NATIVE 3-forms on R^20 (the 21 A5-orbit
forms, a basis of all A5-invariant 3-forms; s4.native_3forms_colour_pencil Th 1) restricted to C select one candidate,
either as "the su(2) preserves the native forms on C" or as "the su(2) is (in) an irreducible stabiliser"?

Part A  the carrier: C = iota3 + H, Pi_C = Pi_iota3 + Pi_H of rank 11, R^20 = 1 + K + C; the four candidates preserve C
        and kill 1 + K; their matrices in an exact basis of C.
Part B  exact characters over the 60 rotations: dim (Lambda^3 C*)^A5 = 4, split 1 (Lambda^3 iota3) + 0 (Lambda^2 iota3 x H)
        + 3 (iota3 x Lambda^2 H) + 0 (Lambda^3 H). Also dim (Lambda^4 C*)^A5 and (Lambda^4 H*)^A5 (recorded, not used).
        The spin-5 character of SO(3), pulled back along any homomorphism A5 -> SO(3), is not chi_C (order-3 values
        -1 or 11 vs 2): no su(2) acting irreducibly on C is normalised by A5.
Part C  the 21 orbit forms restricted to C: block vanishing (Lambda^2 iota3 x H and Lambda^3 H parts are 0), rank of the
        restriction map, vol_iota3 in its image.
Part D  annihilators: which candidates preserve the native forms on C. f1 and f3 preserve exactly the vol_iota3 line;
        f13 and f4 preserve every native form; in the pencil a f1 + c f3 exactly [a:c] = [mu3:mu1] preserves them.
Part E  stabilisers in so(C) (dim 55) of all 21 restricted orbit forms and of one generic native combination: exact
        dimensions; each equals its block-diagonal part (so(iota3) + so(H)), hence preserves iota3: reducible on C.

Exactness: Q(sqrt5) via python-flint fmpq_mat pairs (KM) and cathedral_engine.fields.Q5; ranks by the chained exact
krank (realified rank over Q).
"""
import contextlib
import io
import itertools
import runpy
import time
from fractions import Fraction as Fr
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
KM, Q5, krank, br, kinv = cc["KM"], cc["Q5"], cc["krank"], cc["br"], cc["kinv"]
F1, F3, F4, FD, mu1, mu3 = cc["F1"], cc["F3"], cc["F4"], cc["FD"], cc["mu1"], cc["mu3"]
FI, FH, Pi3, Ph, P1, PK, ID20, mu_of = cc["FI"], cc["FH"], cc["Pi3"], cc["Ph"], cc["P1"], cc["PK"], cc["ID20"], cc["mu_of"]
FPERM = g["FPERM"]
from flint import fmpq, fmpq_mat  # noqa: E402

CHECKS = []


def ok(cond, msg):
    if not cond:
        raise SystemExit("FAIL: " + msg)
    CHECKS.append(msg)


# ============================================================================ Part A: the joint carrier C
COLS = FI + FH                                     # 3 + 8 exact columns: iota3 first, then H
N = 11
BC = KM.of([[COLS[j].entry(i, 0) for j in range(N)] for i in range(20)])
PC = Pi3 + Ph
ok((PC * BC - BC).zero() and krank([c.vec() for c in COLS]) == N,
   "A1: the 3 iota3-columns and 8 H-columns are 11 independent exact vectors of C = iota3 + H")
ok((PC * PC - PC).zero() and (PC.T() - PC).zero() and PC.tr() == Q5(11) and (P1 + PK + PC - ID20).zero(),
   "A2: Pi_C = Pi_iota3 + Pi_H is the orthogonal projector of rank 11 and R^20 = 1 + K + C: C = (1 + K)^perp")
GI = kinv(BC.T() * BC)
SU2 = {"f1": F1, "f3": F3, "f13": FD, "f4": F4}
for nm, Fm in SU2.items():
    ok(all((X * (P1 + PK)).zero() and ((P1 + PK) * X).zero() for X in Fm),
       f"A3[{nm}]: {nm} kills 1 + K and preserves C (it acts on C only)")
ok(all((X * Ph).zero() for X in F1) and all((X * Pi3).zero() for X in F3 + F4),
   "A4: f1 acts on iota3 only; f3 and f4 act on H only; so C is the smallest carrier holding all candidates")


def coords(X):
    """matrix of X on C in the basis BC (X BC = BC M); X must preserve C."""
    M = GI * BC.T() * X * BC
    ok((BC * M - X * BC).zero(), "A5: X preserves C and its coordinate matrix is exact")
    return M


MC = {nm: [coords(X) for X in Fm] for nm, Fm in SU2.items()}
print(f"[{time.time() - T0:.1f}s] Part A done")

# ============================================================================ Part B: characters
ZERO = Q5(0)


def pw(p, k):
    q = list(range(20))
    for _ in range(k):
        q = [p[i] for i in q]
    return q


def chi(P, p):
    """tr(rho(g) P) with rho(g) e_k = e_{p[k]}."""
    return sum((P.entry(k, p[k]) for k in range(20)), ZERO)


CH = {}
for nm, P in (("I", Pi3), ("H", Ph)):
    CH[nm] = [[chi(P, pw(p, k)) for k in (1, 2, 3, 4)] for p in FPERM]
CH["C"] = [[a + b for a, b in zip(ci, ch)] for ci, ch in zip(CH["I"], CH["H"])]


def lam2(c):
    return (c[0] * c[0] - c[1]) * Q5(Fr(1, 2))


def lam3(c):
    return (c[0] * c[0] * c[0] - Q5(3) * c[1] * c[0] + Q5(2) * c[2]) * Q5(Fr(1, 6))


def lam4(c):
    return (c[0] ** 4 - Q5(6) * c[0] * c[0] * c[1] + Q5(3) * c[1] * c[1] + Q5(8) * c[0] * c[2] - Q5(6) * c[3]) * Q5(Fr(1, 24))


def avg(vals):
    return sum(vals, ZERO) * Q5(Fr(1, 60))


d3 = {"C": avg([lam3(c) for c in CH["C"]]), "I3": avg([lam3(c) for c in CH["I"]]),
      "I2H": avg([lam2(ci) * ch[0] for ci, ch in zip(CH["I"], CH["H"])]),
      "IH2": avg([ci[0] * lam2(ch) for ci, ch in zip(CH["I"], CH["H"])]), "H3": avg([lam3(c) for c in CH["H"]])}
print("    dims of A5-invariant 3-forms:", {k: str(v) for k, v in d3.items()})
ok(d3["C"] == Q5(4) and d3["I3"] == Q5(1) and d3["I2H"] == ZERO and d3["IH2"] == Q5(3) and d3["H3"] == ZERO,
   "B1: dim (Lambda^3 C*)^A5 = 4 = 1 (Lambda^3 iota3: vol) + 0 (Lambda^2 iota3 x H) + 3 (iota3 x Lambda^2 H) + 0 "
   "(Lambda^3 H) (exact characters over the 60 rotations)")
d4C, d4H = avg([lam4(c) for c in CH["C"]]), avg([lam4(c) for c in CH["H"]])
print(f"    dim (Lambda^4 C*)^A5 = {d4C}, dim (Lambda^4 H*)^A5 = {d4H}")
ok(d4C.b == 0 and d4H.b == 0 and d4C.a.denominator == 1 and d4H.a.denominator == 1,
   f"B2: dim (Lambda^4 C*)^A5 = {d4C} and dim (Lambda^4 H*)^A5 = {d4H} (exact; recorded for the next question)")


def order(p):
    k, q = 1, list(p)
    while q != list(range(20)):
        q = [p[i] for i in q]
        k += 1
    return k


def spin_char(L, n):
    """sum_{m=-L..L} zeta^m for zeta a primitive n-th root of unity, when all nonzero residues occur equally often."""
    cnt = [0] * n
    for m in range(-L, L + 1):
        cnt[m % n] += 1
    if n == 1:
        return 2 * L + 1
    assert len(set(cnt[1:])) == 1
    return cnt[0] - cnt[1]


ORD = [order(p) for p in FPERM]
ok(sorted(set(ORD)) == [1, 2, 3, 5] and [ORD.count(k) for k in (1, 2, 3, 5)] == [1, 15, 20, 24],
   "B3: the 60 face rotations have orders 1, 2, 3, 5 with class sizes 1, 15, 20, 24")
s5 = {n: spin_char(5, n) for n in (1, 2, 3, 5)}
ok(s5 == {1: 11, 2: -1, 3: -1, 5: 1}, "B4: the spin-5 (L = 5) character of SO(3) at rotations of order 1, 2, 3, 5 is "
                                        "11, -1, -1, 1 (any angle of the given order)")
c3 = {c[0] for c, n in zip(CH["C"], ORD) if n == 3}
ok(c3 == {Q5(2)}, "B5: chi_C = 2 at every rotation of order 3 (exact)")
ok(Q5(s5[3]) not in c3 and Q5(11) not in c3,
   "B6: chi_C is neither the spin-5 character pulled back along an embedding A5 -> SO(3) (value -1 at order 3) nor "
   "along the trivial map (11): no A5-normalised su(2) acts on C by spin 5")
print(f"[{time.time() - T0:.1f}s] Part B done")

# ============================================================================ Part C: native 3-forms restricted to C


def perm_sign(seq):
    s = 1
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            if seq[i] > seq[j]:
                s = -s
    return s


def oriented(trip):
    srt = tuple(sorted(trip))
    return srt, perm_sign([srt.index(x) for x in trip])


where, ORB = {}, []
for tri in itertools.combinations(range(20), 3):
    if frozenset(tri) in where:
        continue
    terms, even = {}, True
    for p in FPERM:
        srt, sg = oriented(tuple(p[x] for x in tri))
        if srt in terms and terms[srt] != sg:
            even = False
        terms[srt] = sg
        where[frozenset(srt)] = len(ORB)
    ORB.append({"rep": tri, "terms": terms, "even": even})
ok(len(ORB) == 21 and all(o["even"] for o in ORB) and sum(len(o["terms"]) for o in ORB) == 1140,
   "C1: the 21 A5-orbit forms on the 1140 face triples (all oriented sums nonzero; the chained basis of all "
   "A5-invariant 3-forms on R^20)")
BCT = BC.T()
TRI = list(itertools.combinations(range(N), 3))


def restrict_C(terms):
    """[T_k] with T_k[i][j] = T(b_i, b_j, b_k) on the basis BC of C."""
    rows = [[Fr(0)] * 20 for _ in range(400)]
    for (a, b, c), s in terms.items():
        s = Fr(s)
        for (x, y, z), sg in (((a, b, c), 1), ((b, c, a), 1), ((c, a, b), 1), ((b, a, c), -1), ((a, c, b), -1),
                              ((c, b, a), -1)):
            rows[x * 20 + y][z] += s * sg
    M = KM(fmpq_mat(400, 20, [fmpq(v.numerator, v.denominator) for r_ in rows for v in r_]), fmpq_mat(400, 20))
    R = M * BC
    out = []
    for k in range(N):
        Sk = KM(fmpq_mat(20, 20, [R.A[a * 20 + b, k] for a in range(20) for b in range(20)]),
                fmpq_mat(20, 20, [R.B[a * 20 + b, k] for a in range(20) for b in range(20)]))
        out.append(BCT * Sk * BC)
    return out


def fvec(T):
    return [T[k].entry(i, j) for (i, j, k) in TRI]


def act(M, T):
    """(X.T)(u,v,w) = -T(Xu,v,w) - T(u,Xv,w) - T(u,v,Xw), in C-coordinates (M = matrix of X on C)."""
    MT = M.T()
    out = []
    for k in range(N):
        Z = -(MT * T[k]) - T[k] * M
        for l in range(N):
            e = M.entry(l, k)
            if not e.is_zero():
                Z = Z - T[l] * e
        out.append(Z)
    return out


RC = [restrict_C(o["terms"]) for o in ORB]
VC = [fvec(T) for T in RC]
IOTA, HH = range(3), range(3, 11)
blk = {"I3": [t for t in TRI if all(x in IOTA for x in t)],
       "I2H": [t for t in TRI if sum(x in IOTA for x in t) == 2],
       "IH2": [t for t in TRI if sum(x in IOTA for x in t) == 1],
       "H3": [t for t in TRI if all(x in HH for x in t)]}
pos = {t: n for n, t in enumerate(TRI)}
ok(all(v[pos[t]].is_zero() for v in VC for t in blk["I2H"] + blk["H3"]),
   "C2: every native 3-form restricts to C with zero Lambda^2 iota3 x H and Lambda^3 H parts (as the characters force)")
rk = krank(VC)
print(f"    rank of the restriction of the 21 orbit forms to C: {rk}")
VOL = [Q5(1) if t == (0, 1, 2) else ZERO for t in TRI]
nvol = sum(1 for v in VC if not v[pos[(0, 1, 2)]].is_zero())
nmix = sum(1 for v in VC if any(not v[pos[t]].is_zero() for t in blk["IH2"]))
nzero = sum(1 for v in VC if all(x.is_zero() for x in v))
print(f"    orbit forms with a vol_iota3 part: {nvol}; with a mixed iota3 x Lambda^2 H part: {nmix}; restricting to 0: {nzero}")
ok(rk == 4, "C3: the 21 native orbit forms restrict onto ALL of (Lambda^3 C*)^A5 (exact rank 4 = B1)")
ok(krank(VC + [VOL]) == rk, "C4: vol_iota3 (the Cartan 3-form of f1's carrier) is the restriction of a native 3-form")
print(f"[{time.time() - T0:.1f}s] Part C done")

# ============================================================================ Part D: annihilators of the candidates


def ann_rank(Ms):
    return krank([sum((fvec(act(M, T)) for M in Ms), []) for T in RC])


AR = {nm: ann_rank(Ms) for nm, Ms in MC.items()}
print("    rank of c -> (X.r(T_c))_X for each candidate:", AR)
ok(AR["f1"] == 3 and AR["f3"] == 3,
   "D1: f1 and f3 each preserve exactly a 1-dim space of native forms on C (rank 3 of 4), namely the vol_iota3 line")
VOLT = [KM.of([[Q5(perm_sign([i, j, k])) if (i < 3 and j < 3 and k < 3 and len({i, j, k}) == 3) else ZERO
                for j in range(N)] for i in range(N)]) for k in range(N)]
ok(fvec(VOLT) == VOL and all(all(x.is_zero() for x in fvec(act(M, VOLT))) for M in MC["f1"] + MC["f3"]),
   "D2: that line is vol_iota3: f1 and f3 both annihilate the volume form of iota3 (exact)")
ok(AR["f13"] == 0 and AR["f4"] == 0,
   "D3: the diagonal f13 = mu3 f1 + mu1 f3 and f4 preserve EVERY native 3-form on C (rank 0)")
OFF = [F1[j] + F3[j] * Q5(2) * mu1 * mu3.inverse() for j in range(3)]
ok(ann_rank([coords(X) for X in OFF]) > 0,
   "D4: an off-diagonal ratio a f1 + c f3, [a:c] = [1 : 2 mu1/mu3], does not preserve them; the condition is linear "
   "in (a, c) and f1 alone fails (D1), so in the pencil a f1 + c f3 exactly the Lie diagonal [mu3:mu1] preserves the "
   "native forms on C")
print(f"[{time.time() - T0:.1f}s] Part D done")

# ============================================================================ Part E: stabilisers in so(C)
CI, CH8 = COLS[:3], COLS[3:]
SOC = [a * b.T() - b * a.T() for i, a in enumerate(COLS) for b in COLS[i + 1:]]
BLK = [a * b.T() - b * a.T() for grp in (CI, CH8) for i, a in enumerate(grp) for b in grp[i + 1:]]
ok(len(SOC) == 55 and krank([X.vec() for X in SOC]) == 55 and len(BLK) == 31,
   "E1: so(C) has the 55 exact elements a b^T - b a^T (a, b basis of C); so(iota3) + so(H) the 31 block ones")
MSOC = [coords(X) for X in SOC]
MBLK = [coords(X) for X in BLK]
COEF = list(range(1, 22))
GENT = [sum((RC[o][k] * Q5(COEF[o]) for o in range(1, 21)), RC[0][k] * Q5(COEF[0])) for k in range(N)]
stabs = []
for nm, T in [(f"O{o}", RC[o]) for o in range(21)] + [("generic (sum (o+1) T_o)", GENT)]:
    v = fvec(T)
    if all(x.is_zero() for x in v):
        stabs.append((nm, 55, 31, "zero form"))
        continue
    ds = 55 - krank([fvec(act(M, T)) for M in MSOC])
    db = 31 - krank([fvec(act(M, T)) for M in MBLK])
    stabs.append((nm, ds, db, ""))
for row in stabs:
    print("    stab_so(C):", row)
nonzero = [r for r in stabs if r[3] == ""]
ok(all(r[1] == r[2] for r in nonzero),
   "E2: for every nonzero native orbit form on C and the generic native combination, dim stab_so(C) = dim of its "
   "block-diagonal part: the stabiliser lies in so(iota3) + so(H), preserves iota3, and is reducible on C")
ok(all(r[1] >= 6 for r in nonzero),
   "E3: every such stabiliser has dimension >= 6 (it contains f13 + f4, D3)")
dgen = [r for r in stabs if r[0].startswith("generic")][0]
print(f"[{time.time() - T0:.1f}s] Part E done")

print(f"PASS s4.su2_3forms_joint_carrier: {len(CHECKS)} named checks ({len(set(CHECKS))} distinct), {time.time() - T0:.1f}s")
print("  exact: dim (Lambda^3 C*)^A5 = 4 on C = iota3 + H (vol_iota3 + 3 mixed iota3 x Lambda^2 H); native forms reach all 4;")
print("  exact: f1 and f3 preserve only the vol_iota3 line; the diagonal mu3 f1 + mu1 f3 (and the 3'-typed f4) preserve")
print("         every native 3-form on C; in the pencil a f1 + c f3 only the Lie diagonal does;")
print(f"  exact: stabilisers in so(C) of the native forms are block diagonal (reducible); generic one has dim {dgen[1]};")
print("  exact: chi_C != spin-5 pull-back, so no A5-normalised su(2) is irreducible on C (with the cited list of 11-dim")
print(f"         irreducible compact Lie algebras: none but so(11)); dim (Lambda^4 C*)^A5 = {d4C}, (Lambda^4 H*)^A5 = {d4H}.")
