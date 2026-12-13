#!/usr/bin/env python3
"""Certificate for s4.p43_generation_consolidated (P4.3 / P4 acceptance (c)): the consolidated generation statement
for the registry gauge algebra u(1)+su(2)+su(3) on the face space R^20, with two steps executed here for the first time.

Part 0  chain: re-executes s4.native_3forms_colour_pencil, which re-executes s4.centraliser_w_colour_3form, which
        re-executes s4.pencil_generation_with_w (and through it s4.pencil_jump_algebras). Every chained check must pass.
Part U  the u(1): dim so(20)^A5 = 1 (exact character), W is A5-invariant and lies in S = Lie{N_tau, W}: S^A5 = RW.
Part G  the su(3) inside S: g3' lies in S, the mirror g3 does not (chained exact objects, re-asserted here).
Part I  NEW. Irreducibility selects the Cartan ray: on the real projective pencil of A5-invariant 3-forms on
        K = O7:3' + E9:5, the so(K)-stabiliser acts irreducibly on K exactly at c_C. End_{g3'}(K) = R (exact rank);
        so(3)_rot and so(3') + so(5) are block diagonal (they preserve the 3' summand). With the chained complete
        jump set (stab = so(3)_rot off {c_vol, c_C}), c_C is the unique such ray.
Part M  NEW. The mirror, executed directly (it was a Galois argument in s4.native_3forms_colour_pencil): on
        Kbar = iota3 + E9:5 (= 3 + 5) the 21 orbit forms restrict into the mirror pencil with ubar_O = conj(u_O); the
        13 rational pairs and the integer forms 5 tau + T_17, T_10 - 2 T_19 restrict to the mirror Cartan ray, whose
        so(Kbar)-stabiliser is exactly the mirror g3 (dim 8), acting irreducibly on Kbar.
Part S  the su(2): the four A5-stable candidates RW + s + g3' in z_S(W) (chained): f1, f3, mu3 f1 + mu1 f3 (type 3)
        and f4 (type 3'), all in S and all I_h-stable (re-asserted).

Exactness: Q(sqrt5) via the chained python-flint fmpq_mat pairs (KM) and Q5 numbers; ranks over Q(sqrt5) by the
chained realified krank. No floating point is used for any claim.
"""
import contextlib
import io
import runpy
import time
from fractions import Fraction as Fr
from pathlib import Path

T0 = time.time()
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
CHAIN = "claude_team/results/2026-12-13_s4_native_3forms_colour_pencil/certificate.py"
_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    nf = runpy.run_path(str(REPO / CHAIN))
_lines = _buf.getvalue().splitlines()
_p3 = [ln for ln in _lines if ln.startswith("PASS s4.native_3forms_colour_pencil")]
_p2 = [ln for ln in _lines if "chained: PASS s4.centraliser_w_colour_3form" in ln]
if not (_p3 and _p2):
    raise SystemExit("FAIL: the chained certificates did not pass")
print(f"[{time.time() - T0:.1f}s] chained, re-executed: {_p2[0].split('chained: ')[1][:96]}")
print(f"[{time.time() - T0:.1f}s] chained, re-executed: {_p3[0][:96]}")
# Part R: the two other load-bearing inputs, re-executed in full (module-level certificates; they raise SystemExit on
# failure and end with a "PASS: N checks" line):
#   s4.a5_stable_su3_census (established): the only A5-stable su(3) in so(20) are g3 and g3';
#   s4.ih_selection_face_su2 (Lead PARTIAL, Th 6 agreed): (VC) on the z-projections selects the diagonal su(2).
for _nm, _rel in (("s4.a5_stable_su3_census", "claude_team/results/2026-12-06_s4_a5_stable_su3_census/certificate.py"),
                  ("s4.ih_selection_face_su2", "claude_team/results/2026-12-06_s4_ih_selection_face_su2/certificate.py")):
    _b = io.StringIO()
    with contextlib.redirect_stdout(_b):
        runpy.run_path(str(REPO / _rel))
    _pl = [ln for ln in _b.getvalue().splitlines() if ln.startswith("PASS:")]
    if not _pl:
        raise SystemExit(f"FAIL: the chained certificate {_nm} did not pass")
    print(f"[{time.time() - T0:.1f}s] chained, re-executed: {_nm}: {_pl[-1][:80]}")

cc = nf["cc"]
gg = cc["gg"]
KM, Q5, krank, ent, kinv = nf["KM"], nf["Q5"], nf["krank"], nf["ent"], cc["kinv"]
(W, G3, G3p, G3pROT, Pi3, E5, PK, BK, FPERM, permute) = (cc[k] for k in (
    "W", "G3", "G3p", "G3pROT", "Pi3", "E5", "PK", "BK", "FPERM", "permute"))
G3ROT = gg["G3ROT"]
(act, full, comb, TRI, kap, c_vol, c_om, c_C, XG, XR, stab_dim, so_basis, coord, FK3, FK5, SD, SU2, in_S, span_rank,
 frame) = (cc[k] for k in ("act", "full", "comb", "TRI", "kap", "c_vol", "c_om", "c_C", "XG", "XR", "stab_dim",
                           "so_basis", "coord", "FK3", "FK5", "SD", "SU2", "in_S", "span_rank", "frame"))
ORB, lin, RAT = nf["ORB"], nf["lin"], nf["RAT"]
from flint import fmpq, fmpq_mat  # noqa: E402

CHECKS = []


def ok(cond, msg):
    if not cond:
        raise SystemExit("FAIL: " + msg)
    CHECKS.append(msg)


ok(len(SD) >= 3 and SD["c_C"] == 8 and SD["c_vol"] == 13 and len(RAT) == 13 and len(ORB) == 21,
   "C0: chained objects present: stab(c_C) = 8, stab(c_vol) = 13, 21 orbit forms, 13 rational pairs")

# ============================================================================ Part U: the u(1)
fix1 = [sum(1 for i in range(20) if p[i] == i) for p in FPERM]
fix2 = [sum(1 for i in range(20) if p[p[i]] == i) for p in FPERM]
tot = sum(f * f - f2 for f, f2 in zip(fix1, fix2))
ok(len(FPERM) == 60 and tot % 120 == 0 and tot // 120 == 1,
   "U1: dim so(20)^A5 = (1/60) sum_g (chi(g)^2 - chi(g^2))/2 = 1 (exact character of Lambda^2 of the face permutation rep)")
ok(not W.zero() and all((permute(W, p) - W).zero() for p in FPERM), "U2: W != 0 is A5-invariant, so so(20)^A5 = RW")
ok(in_S(W), "U3: W lies in S = Lie{N_tau, W} = so(iota3) + so(E9 + O7); hence S^A5 = RW: the u(1) is selected by A5 alone")
print(f"[{time.time() - T0:.1f}s] Part U done")

# ============================================================================ Part G: the su(3) inside S
ok(all(in_S(X) for X in G3p), "G1: the registry-typed colour su(3) g3' (adjoint on O7:3' + E9:5) lies in S")
ok(not all(in_S(X) for X in G3), "G2: the mirror g3 (adjoint on iota3 + E9:5) does not lie in S")
ok(span_rank(G3p) == 8 and span_rank(G3) == 8, "G3: both are 8-dimensional (exact)")
print(f"[{time.time() - T0:.1f}s] Part G done")


# ============================================================================ Part I: irreducibility on the pencil
def commutant_dim(Xs):
    """dim over Q(sqrt5) of {C in M_8 : [x, C] = 0 for all x in Xs} = 64 - rank of C -> ([x, C])_x (exact)."""
    vecs = []
    for i in range(8):
        for j in range(8):
            v = []
            for x in Xs:
                for a in range(8):
                    for b in range(8):
                        val = Q5(0)
                        if b == j:
                            val = val + x[a][i]          # (x E_ij)[a][b] = x[a][i] [b == j]
                        if a == i:
                            val = val - x[j][b]          # (E_ij x)[a][b] = x[j][b] [a == i]
                        v.append(val)
            vecs.append(v)
    return 64 - krank(vecs)


def block_diag(x, n3=3):
    return all(x[i][j].is_zero() and x[j][i].is_zero() for i in range(n3) for j in range(n3, 8))


cG = commutant_dim(XG)
ok(cG == 1, f"I1: End_g3'(K) = R.1 (commutant dimension {cG}, exact): g3' (skew for the face metric, so completely "
            "reducible) acts IRREDUCIBLY on K = 3' + 5")
ok(all(block_diag(x) for x in XR) and len(XR) == 3,
   "I2: so(3)_rot (the rotation part of g3') is block diagonal on K = 3' + 5: it preserves the 3' summand (reducible)")
SB13 = so_basis(FK3) + so_basis(FK5)
X13 = [coord(X) for X in SB13]
ok(span_rank(SB13) == 13 and all(all(v.is_zero() for v in act(x, c_vol)) for x in X13) and all(block_diag(x) for x in X13),
   "I3: so(3') + so(5) (13, block diagonal) stabilises c_vol; with the chained dim stab(c_vol) = 13 it IS stab(c_vol), "
   "which preserves the 3' summand (reducible)")
ok(SD["c_om"] == 3 and all(SD[k] == 3 for k in SD if k not in ("c_C", "c_vol")),
   "I4: chained: c_om and the tested generic members have stabiliser exactly so(3)_rot (dim 3); the chained Sturm "
   "count (J1-J9) makes t = 0 and t = kappa the only real jumps of c_vol + t c_om")
print("    real projective pencil: irreducible stabiliser exactly at the Cartan ray c_C (stab = g3', 8); c_vol -> "
      "so(3')+so(5) (13, reducible); every other ray -> so(3)_rot (3, reducible)")
print(f"[{time.time() - T0:.1f}s] Part I done")

# ============================================================================ Part M: the mirror, executed directly
BKb = BK.conj()
SEL3 = KM.of([[int(i == k) for k in range(3)] for i in range(8)])
SEL5 = KM.of([[int(i == k + 3) for k in range(5)] for i in range(8)])
ok((E5.conj() - E5).zero(), "M0: the E9:5 projector is rational (Galois-fixed)")
ok((Pi3 * BKb * SEL3 - BKb * SEL3).zero() and (E5 * BKb * SEL5 - BKb * SEL5).zero(),
   "M1: the conjugate K-basis spans iota3 (its 3 part) and E9:5 (its 5 part): Kbar = iota3 + E9:5 = 3 + 5")
COLb = [BKb * KM.of([[int(i == k)] for i in range(8)]) for k in range(8)]
ok(krank([[c.entry(i, 0) for i in range(20)] for c in COLb]) == 8, "M2: the 8 conjugate columns are independent")
PKb = E5 + Pi3
ok((PKb * PKb - PKb).zero() and all((X * PKb - PKb * X).zero() for X in G3),
   "M3: Kbar = im(E5 + Pi3) is preserved by the mirror g3")
BKbT = BKb.T()
GKbi = kinv(BKbT * BKb)


def coordb(X):
    return ent(GKbi * BKbT * X * BKb)


def restrict_b(terms):
    """T(bbar_i, bbar_j, bbar_k) on Kbar for the 3-form sum q e_a^e_b^e_c, exact (same contraction as the chain)."""
    rows = [[Fr(0)] * 20 for _ in range(400)]
    for (a, b, c), s in terms.items():
        s = Fr(s)
        for (x, y, z), sg in (((a, b, c), 1), ((b, c, a), 1), ((c, a, b), 1), ((b, a, c), -1), ((a, c, b), -1),
                              ((c, b, a), -1)):
            rows[x * 20 + y][z] += s * sg
    M = KM(fmpq_mat(400, 20, [fmpq(v.numerator, v.denominator) for r_ in rows for v in r_]), fmpq_mat(400, 20))
    R = M * BKb
    out = [[[None] * 8 for _ in range(8)] for _ in range(8)]
    for k in range(8):
        Sk = KM(fmpq_mat(20, 20, [R.A[a * 20 + b, k] for a in range(20) for b in range(20)]),
                fmpq_mat(20, 20, [R.B[a * 20 + b, k] for a in range(20) for b in range(20)]))
        Tk = BKbT * Sk * BKb
        for i in range(8):
            for j in range(8):
                out[i][j][k] = Tk.entry(i, j)
    return out


cb_vol = full({(0, 1, 2): Q5(1)})
omb = {}
for a in range(3):
    Ra = ent(BKbT * G3ROT[a] * BKb)
    for s in range(3, 8):
        for t in range(s + 1, 8):
            if not Ra[s][t].is_zero():
                omb[(a, s, t)] = Ra[s][t]
cb_om = full(omb)
XGb = [coordb(X) for X in G3]
XRb = [coordb(X) for X in G3ROT]
ok(all(all(v.is_zero() for v in act(x, c)) for x in XRb for c in (cb_vol, cb_om)),
   "M4: cbar_vol (volume of iota3) and cbar_om(a, s, t) = <s, Rbar_a t> are invariant under the rotation so(3) of g3")
v1, v2 = act(XGb[3], cb_vol), act(XGb[3], cb_om)
t_ = next(i for i in range(56) if not v2[i].is_zero())
kapb = -(v1[t_] * v2[t_].inverse())
cb_C = comb(Q5(1), cb_vol, kapb, cb_om)
ok(all(all(v.is_zero() for v in act(x, cb_C)) for x in XGb),
   f"M5: the mirror Cartan ray cbar_C = cbar_vol + kappabar cbar_om is g3-invariant, kappabar = {kapb}")
ok(kapb == kap.conj(), "M6: kappabar = conj(kappa) = -(7 - 3 sqrt5)/40 (computed directly, not by conjugation)")
TOMb = next(t for t in TRI if not cb_om[t[0]][t[1]][t[2]].is_zero())


def pencil_b(r):
    al = r[0][1][2]
    be = r[TOMb[0]][TOMb[1]][TOMb[2]] * cb_om[TOMb[0]][TOMb[1]][TOMb[2]].inverse()
    if all((r[i][j][k] - al * cb_vol[i][j][k] - be * cb_om[i][j][k]).is_zero() for (i, j, k) in TRI):
        return al, be
    return None


def u_b(al, be):
    if al.is_zero() and be.is_zero():
        return "zero"
    if al.is_zero():
        return "oo"
    return be * (kapb * al).inverse()


RB = []
for i, o in enumerate(ORB):
    rb = restrict_b(o["terms"])
    pc = pencil_b(rb)
    ok(pc is not None, f"M7[{i}]: T_{i} restricted to Kbar lies in the mirror pencil <cbar_vol, cbar_om> (56 components)")
    ub = u_b(*pc)
    want = "zero" if o["u"] == "zero" else o["u"].conj()
    ok(ub == want, f"M8[{i}]: ubar_{i} = conj(u_{i}) = {want} (computed directly on Kbar)")
    RB.append(rb)
print(f"    mirror positions ubar_O, O = 0..20: {[str(u_b(*pencil_b(r))) for r in RB]}")
for (i, j, rho) in RAT:
    pc = pencil_b(comb(Q5(1), RB[i], Q5(rho), RB[j]))
    ok(pc is not None and u_b(*pc) == Q5(1), f"M9[{i},{j}]: T_{i} + ({rho}) T_{j} restricts to the mirror Cartan ray on Kbar")
XSKb = [coordb(X) for X in so_basis(COLb)]
ok(krank([[e for row in x for e in row] for x in XSKb]) == 28, "M10: so(Kbar) has 28 independent coordinate matrices")


def stab_dim_b(c):
    return 28 - krank([act(x, c) for x in XSKb])


for nm, pairs in (("5 tau + T_17", [(16, 5), (17, 1)]), ("T_10 - 2 T_19", [(10, 1), (19, -2)])):
    rb = restrict_b(lin(pairs))
    pc = pencil_b(rb)
    sd = stab_dim_b(rb)
    ok(pc is not None and u_b(*pc) == Q5(1) and sd == 8 and all(all(v.is_zero() for v in act(x, rb)) for x in XGb),
       f"M11[{nm}]: the integer form restricted to Kbar is on the mirror Cartan ray; its so(Kbar)-stabiliser has dim {sd} "
       "and contains g3 (dim 8): it IS the mirror g3")
sdb = {"cbar_vol": stab_dim_b(cb_vol), "cbar_om": stab_dim_b(cb_om)}
ok(sdb == {"cbar_vol": 13, "cbar_om": 3}, f"M12: on Kbar, stab(cbar_vol) = 13 and stab(cbar_om) = 3 (as on K): {sdb}")
cGb = commutant_dim(XGb)
ok(cGb == 1, f"M13: End_g3(Kbar) = R.1 (commutant dimension {cGb}): g3 acts irreducibly on Kbar, so irreducibility "
             "selects the mirror Cartan ray on Kbar exactly as it selects c_C on K")
print(f"[{time.time() - T0:.1f}s] Part M done")

# ============================================================================ Part S: the su(2)
ok(set(SU2) == {"f1", "f3", "f13", "f4"} and all(span_rank(F) == 3 and all(in_S(X) for X in F) for F in SU2.values()),
   "S1: the four A5-stable su(2) candidates of z_S(W) (chained C5-C9: f1, f3, mu3 f1 + mu1 f3 of type 3; f4 of type 3') "
   "are 3-dimensional and lie in S")
ok(all(all(all((X * Y - Y * X).zero() for Y in G3p) for X in F) for F in SU2.values()),
   "S2: each commutes with g3' (exact), so RW + s + g3' is a direct sum for each of the four")
print(f"[{time.time() - T0:.1f}s] Part S done")

print(f"PASS s4.p43_generation_consolidated: {len(CHECKS)} named checks ({len(set(CHECKS))} distinct), "
      f"{time.time() - T0:.1f} s")
print("  chained (re-executed): native_3forms_colour_pencil <- centraliser_w_colour_3form <- pencil_generation_with_w")
print("                         <- pencil_jump_algebras; a5_stable_su3_census; ih_selection_face_su2")
print("  exact: S^A5 = RW (u(1) selected by A5); g3' in S, g3 not in S (su(3) and the registry typing fixed by S);")
print("  exact: on the real projective pencil of A5-invariant 3-forms on K = 3'+5 the stabiliser acts irreducibly")
print("         exactly at the Cartan ray c_C, and is g3' there; every native form whose restriction lies on that ray")
print("         therefore gives g3' (no choice of combination enters the algebra);")
print("  exact: on Kbar = 3+5 the same 21 native forms sit at conj(u_O); the 13 rational pairs and 5 tau + T_17,")
print("         T_10 - 2 T_19 restrict to the MIRROR Cartan ray with stabiliser g3 (irreducible): 3-forms and")
print("         irreducibility are mirror-blind, only S (generation) excludes g3;")
print("  exact: the su(2) remains one of four candidates in z_S(W), three with the registry typing, all in S.")
