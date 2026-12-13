#!/usr/bin/env python3
"""Certificate for s4.native_3forms_colour_pencil (P4.3 / acceptance (c)): which NATIVE 3-forms on the face space R^20
restrict to the colour carrier K = 3' + 5 as the Cartan ray c_C of s4.centraliser_w_colour_3form (Th 4)?

Native class.  A 3-form built from the oriented icosahedron alone is invariant under its orientation-preserving
automorphisms, the 60 face rotations A5. (Lambda^3 R^20)^A5 has the canonical basis of A5-orbit sums of oriented face
triples ("orbit forms"), one per combinatorial type of face triple.

Part A  the A5-orbits on the 1140 face triples: 21 orbits (18 of size 60, 3 of size 20); every stabiliser acts on its
        triple by an even permutation, so all 21 oriented orbit sums are nonzero; with disjoint supports they are
        independent, and dim (Lambda^3 R^20)^A5 = 21 (exact character): the orbit forms are a BASIS of all A5-invariant
        3-forms on the face space.
Part B  restriction r(T) := T|_K of every orbit form, exactly over Q(sqrt5), in the K-basis of the chained certificate:
        each lies in the pencil alpha c_vol + beta c_om (all 56 components). Normalisation-free position on the pencil:
        u = beta / (kappa alpha) (u = 1: Cartan ray c_C; u = 0: c_vol; u = oo: c_om).
Part C  classification: 3 orbit forms restrict to 0; the other 18 have u in an explicit list of 12 values, none of
        them 0, 1 or oo; the stabiliser in so(K) of each of those 12 rays is exactly the rotation so(3) (dim 3, exact),
        matching the complete jump set of the chained Th 4. r has rank 2: the native forms reach the whole pencil.
Part D  parity: P acts on K by -1 on 3' and +1 on 5, so P* c = -c on the whole pencil; every P-even native 3-form
        restricts to 0; the P-action on the orbits is consistent with r (exact).
Part E  operator-built native 3-forms:
        (E1) pointwise product of face functions dressed by any A5-equivariant operators: Alt = 0 on K (structural
             lemma; checked for X in {1, face adjacency, P});
        (E2) theta_1, theta_2 = Alt sum_k <u, O_k v> (B w)_k (pentagon resp. pentagram at vertex k times the vertex-face
             incidence of k): explicit u-values, not 1;
        (E3) tau = the oriented edge-neighbour triangle of each face (the size-20 orbit of type (2,2,2)): u = 1/3.
Part F  the Cartan ray is reached only by combinations: the ratio constraint is one Q(sqrt5)-linear condition, and
        the 2-orbit combinations that reach it are listed for the three size-20 (axial) orbits.

Exactness: Q(sqrt5) via python-flint fmpq_mat pairs (KM) and cathedral_engine.fields.Q5 (Fraction pairs). Stabiliser
dimensions use the chained exact rank (krank over Q(sqrt5)).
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
KM, Q5, krank, ent = cc["KM"], cc["Q5"], cc["krank"], cc["ent"]
BK, c_vol, c_om, kap, comb, stab_dim = cc["BK"], cc["c_vol"], cc["c_om"], cc["kap"], cc["comb"], cc["stab_dim"]
TRI8 = cc["TRI"]
FPERM, PINV, FACES, O1, O2 = g["FPERM"], g["PINV"], g["FACES"], g["O1"], g["O2"]
PK, E5, O3p = cc["PK"], cc["E5"], cc["O3p"]
from flint import fmpq, fmpq_mat  # noqa: E402

CHECKS = []


def ok(cond, msg):
    if not cond:
        raise SystemExit("FAIL: " + msg)
    CHECKS.append(msg)


S5 = Q5(0, 1)
PHI = Q5(Fr(1, 2), Fr(1, 2))
ok(kap == -(PHI ** 4) * Q5(Fr(1, 20)), f"K0: kappa = {kap} = -phi^4/20 (chained normalisation)")


def perm_sign(seq):
    s = 1
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            if seq[i] > seq[j]:
                s = -s
    return s


def oriented(trip):
    """(sorted triple, sign of the permutation that sorts it)."""
    srt = tuple(sorted(trip))
    return srt, perm_sign([srt.index(x) for x in trip])


# ============================================================================ Part A: orbit forms = basis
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
sizes = sorted(len(o["terms"]) for o in ORB)
ok(len(ORB) == 21 and sizes == [20] * 3 + [60] * 18 and sum(sizes) == 1140,
   "A1: A5 has 21 orbits on the 1140 face triples: 18 free (size 60) and 3 of size 20 (stabiliser Z3)")
ok(all(o["even"] for o in ORB), "A2: every stabiliser acts on its triple by an even permutation (a Z3 acts as a 3-cycle; "
                                 "no involution fixes a face), so all 21 oriented orbit sums are nonzero")
fix = [sum(1 for i in range(20) if p[i] == i) for p in FPERM]


def pw(p, k):
    q = list(range(20))
    for _ in range(k):
        q = [p[i] for i in q]
    return q


chi3 = [(f ** 3 - 3 * sum(1 for i in range(20) if pw(p, 2)[i] == i) * f + 2 * sum(1 for i in range(20) if pw(p, 3)[i] == i))
        for p, f in zip(FPERM, fix)]
ok(sum(chi3) % 360 == 0 and sum(chi3) // 360 == 21,
   "A3: dim (Lambda^3 R^20)^A5 = (1/60) sum_g chi_Lambda3(g) = 21 (exact character): the 21 orbit forms (disjoint "
   "supports) are a basis of ALL A5-invariant 3-forms on the face space")
adj = [[len(set(FACES[i]) & set(FACES[j])) == 2 for j in range(20)] for i in range(20)]
DIST = []
for i in range(20):
    d, fr = [-1] * 20, [i]
    d[i] = 0
    while fr:
        nx = []
        for x in fr:
            for y in range(20):
                if adj[x][y] and d[y] < 0:
                    d[y] = d[x] + 1
                    nx.append(y)
        fr = nx
    DIST.append(d)
for o in ORB:
    a, b, c = o["rep"]
    o["dist"] = tuple(sorted((DIST[a][b], DIST[b][c], DIST[a][c])))
    o["vert"] = len(set(FACES[a]) & set(FACES[b]) & set(FACES[c]))
print(f"[{time.time() - T0:.1f}s] Part A done")

# ============================================================================ Part B: restriction to K
BKT = BK.T()


def restrict(terms):
    """terms: {(a<b<c): q} for the 3-form sum q e_a^e_b^e_c on R^20; returns c[i][j][k] = T(b_i, b_j, b_k) on K."""
    rows = [[Fr(0)] * 20 for _ in range(400)]
    for (a, b, c), s in terms.items():
        s = Fr(s)
        for (x, y, z), sg in (((a, b, c), 1), ((b, c, a), 1), ((c, a, b), 1), ((b, a, c), -1), ((a, c, b), -1),
                              ((c, b, a), -1)):
            rows[x * 20 + y][z] += s * sg
    M = KM(fmpq_mat(400, 20, [fmpq(v.numerator, v.denominator) for r_ in rows for v in r_]), fmpq_mat(400, 20))
    R = M * BK
    out = [[[None] * 8 for _ in range(8)] for _ in range(8)]
    for k in range(8):
        Sk = KM(fmpq_mat(20, 20, [R.A[a * 20 + b, k] for a in range(20) for b in range(20)]),
                fmpq_mat(20, 20, [R.B[a * 20 + b, k] for a in range(20) for b in range(20)]))
        Tk = BKT * Sk * BK
        for i in range(8):
            for j in range(8):
                out[i][j][k] = Tk.entry(i, j)
    return out


TOM = next(t for t in TRI8 if not c_om[t[0]][t[1]][t[2]].is_zero())


def pencil_coords(r):
    """(alpha, beta) with r = alpha c_vol + beta c_om, checked on all 56 components; None if r is not in the pencil."""
    al = r[0][1][2]
    be = r[TOM[0]][TOM[1]][TOM[2]] * c_om[TOM[0]][TOM[1]][TOM[2]].inverse()
    if all((r[i][j][k] - al * c_vol[i][j][k] - be * c_om[i][j][k]).is_zero() for (i, j, k) in TRI8):
        return al, be
    return None


def u_of(al, be):
    if al.is_zero() and be.is_zero():
        return "zero"
    if al.is_zero():
        return "oo"
    return be * (kap * al).inverse()


for o in ORB:
    pc = pencil_coords(restrict(o["terms"]))
    ok(pc is not None, f"B1[{o['rep']}]: the restriction to K lies in the pencil <c_vol, c_om> (56 components, exact)")
    o["ab"] = pc
    o["u"] = u_of(*pc)
print(f"[{time.time() - T0:.1f}s] Part B done")

# ============================================================================ Part C: the classification
N9 = Fr(1, 9)
EXPECT = {  # u = t / kappa, normalisation-free; closed forms in Q(sqrt5)
    0: Q5(2, -1) * Q5(N9), 1: Q5(1, -2) * Q5(N9), 2: "zero", 3: Q5(-2, -1) * Q5(N9), 4: Q5(-N9), 5: Q5(-N9),
    6: Q5(0, -N9), 7: Q5(0, -N9), 8: Q5(0, N9), 9: "zero", 10: Q5(N9), 11: Q5(2, 1) * Q5(N9), 12: Q5(N9),
    13: "zero", 14: Q5(0, N9), 15: Q5(1, 2) * Q5(N9), 16: Q5(Fr(1, 3)), 17: Q5(-N9), 18: Q5(-2, 1) * Q5(N9),
    19: Q5(Fr(-1, 3)), 20: Q5(Fr(-1, 3)),
}
for i, o in enumerate(ORB):
    ok(o["u"] == EXPECT[i], f"C1[{i}]: orbit {i} (rep {o['rep']}, distances {o['dist']}, common vertices {o['vert']}, "
                            f"size {len(o['terms'])}): u = {o['u']}")
ZERO = [i for i, o in enumerate(ORB) if o["u"] == "zero"]
ok(ZERO == [2, 9, 13], "C2: exactly three orbit forms (2, 9, 13) restrict to 0 on K")
ok(all(o["u"] not in ("oo",) and o["u"] != Q5(1) and o["u"] != Q5(0) for o in ORB if o["u"] != "zero"),
   "C3: no orbit form restricts to the Cartan ray (u = 1), to c_vol (u = 0) or to c_om (u = oo)")
UV = []
for o in ORB:
    if o["u"] != "zero" and all(o["u"] != v for v in UV):
        UV.append(o["u"])
ok(len(UV) == 12, "C4: the 18 nonzero restrictions occupy 12 distinct rays of the pencil")
for v in UV:
    o = next(o for o in ORB if o["u"] == v)
    al, be = o["ab"]
    sd = stab_dim(comb(al, c_vol, be, c_om))
    ok(sd == 3, f"C5[u = {v}]: stab_so(K) of this ray is exactly the rotation so(3) (dim {sd}, exact)")
AB = [[x for x in o["ab"]] for o in ORB]
ok(krank([[a, b] for a, b in AB]) == 2, "C6: r has rank 2 on the 21-dim space: native 3-forms reach every ray of the "
                                        "pencil, the Cartan ray included, but only as combinations")
mx = max(abs(float(o["u"])) for o in ORB if o["u"] != "zero")
ok(all((o["u"] * o["u"]) < Q5(1) for o in ORB if o["u"] != "zero"),
   f"C7: every orbit form has |u| < 1 (max |u| = (1+2 sqrt5)/9 = {mx:.4f}, orbit 15): all sit strictly between the "
   "Cartan ray and its reflection u = -1")
print(f"[{time.time() - T0:.1f}s] Part C done")

# ============================================================================ Part D: parity
Pm = KM.of([[1 if PINV[j] == i else 0 for j in range(20)] for i in range(20)])
ok((Pm * E5 - E5).zero() and (Pm * O3p + O3p).zero(), "D1: P = +1 on E9:5 and -1 on O7:3' (K = 5 even + 3' odd)")
gamP = cc["coord"](Pm)
ok(all(all((v + c[t_[0]][t_[1]][t_[2]]).is_zero() for t_, v in cc["transform"](c, gamP).items()) for c in (c_vol, c_om)),
   "D2: c(Pu, Pv, Pw) = -c(u, v, w) for c_vol and c_om (exact): P* = -1 on the whole pencil, so every P-even 3-form on "
   "R^20 restricts to 0 on K")
for i, o in enumerate(ORB):
    srt, sg = oriented(tuple(PINV[x] for x in o["rep"]))
    j = where[frozenset(srt)]
    eps = ORB[j]["terms"][srt] * sg
    o["P"] = (j, eps)
    al, be = o["ab"]
    al2, be2 = ORB[j]["ab"]
    ok((al2 * Q5(eps) + al).is_zero() and (be2 * Q5(eps) + be).is_zero(),
       f"D3[{i}]: P T_{i} = {eps:+d} T_{j} and r(P T) = -r(T): consistent (exact)")
ok(ORB[2]["P"] == (2, 1), "D4: orbit 2 is P-even (P T_2 = +T_2): its zero restriction is forced by parity; orbits 9, 13 "
                          "(P T_9 = -T_13) restrict to 0 for a different reason")
print(f"[{time.time() - T0:.1f}s] Part D done")

# ============================================================================ Part E: operator-built native forms
# (E1) pointwise product dressed by A5-equivariant operators: m(Xu, Yv, Zw) = sum_x (Xu)(x)(Yv)(x)(Zw)(x).
#      X|_K = x3 P_3' + x5 P_5 (multiplicity-one isotypics), so m(X., Y., Z.)|_K is a sum of m(P_i., P_j., P_k.),
#      i, j, k in {3', 5}; two labels repeat, m is symmetric in those two slots, and Alt kills each term.
AF = KM.of([[1 if adj[i][j] else 0 for j in range(20)] for i in range(20)])
ID = KM.of([[int(i == j) for j in range(20)] for i in range(20)])
ok(all((Pm2 * AF - AF * Pm2).zero() for Pm2 in [KM.of([[1 if p[j] == i else 0 for j in range(20)] for i in range(20)])
                                                for p in FPERM[:5]]), "E1a: the face adjacency commutes with rotations")


def mform_K(X):
    """Alt_{u,v,w} m(u, v, X w) on K-basis vectors, exact."""
    XB, BE = ent(X * BK), ent(BK)
    out = []
    for (i, j, k) in TRI8:
        s = Q5(0)
        for (a, b, c), sg in (((i, j, k), 1), ((j, k, i), 1), ((k, i, j), 1), ((j, i, k), -1), ((i, k, j), -1),
                              ((k, j, i), -1)):
            s = s + sum((BE[x][a] * BE[x][b] * XB[x][c] for x in range(20)), Q5(0)) * Q5(sg)
        out.append(s)
    return out


for nm, X in (("1", ID), ("adjacency", AF), ("P", Pm)):
    ok(all(v.is_zero() for v in mform_K(X)), f"E1b[{nm}]: Alt m(u, v, X w) = 0 on K (pointwise product + equivariant "
                                             f"dressing gives no 3-form on 3'+5)")
INC = [[1 if k in FACES[c] else 0 for c in range(20)] for k in range(12)]


def theta(Ok):
    """Alt sum_k <u, O_k v> (B w)_k, as {(a<b<c): q}."""
    T = {}
    for k in range(12):
        for a in range(20):
            for b in range(20):
                if Ok[k][a][b]:
                    for c in range(20):
                        if INC[k][c] and len({a, b, c}) == 3:
                            srt, sg = oriented((a, b, c))
                            T[srt] = T.get(srt, Fr(0)) + Fr(Ok[k][a][b] * sg, 6)
    return {t_: v for t_, v in T.items() if v}


TH = {}
for nm, Ok in (("theta_1 (pentagon x incidence)", O1), ("theta_2 (pentagram x incidence)", O2)):
    T = theta(Ok)
    inv = all(all(T.get(oriented(tuple(p[x] for x in t_))[0], 0) * oriented(tuple(p[x] for x in t_))[1] == v
                  for t_, v in T.items()) for p in FPERM)
    ok(inv, f"E2a[{nm}]: A5-invariant")
    coeff = {}
    for t_, v in T.items():
        j = where[frozenset(t_)]
        cj = v * ORB[j]["terms"][t_]
        ok(coeff.setdefault(j, cj) == cj, f"E2b[{nm}]: constant on orbit {j}")
    pc = pencil_coords(restrict(T))
    ok(pc is not None, f"E2c[{nm}]: restriction lies in the pencil")
    TH[nm] = (coeff, u_of(*pc))
    print(f"    {nm}: orbit coordinates {dict(sorted(coeff.items()))}, u = {TH[nm][1]}")
ok(TH["theta_1 (pentagon x incidence)"] == ({0: Fr(1, 3), 1: Fr(2, 3)}, Q5(0, Fr(-11, 45))) and
   TH["theta_2 (pentagram x incidence)"] == ({0: Fr(2, 3), 1: Fr(-1, 3)}, Q5(Fr(1, 9), Fr(-2, 15))),
   "E2d: theta_1 = (T_0 + 2 T_1)/3 with u = -11 sqrt5/45 and theta_2 = (2 T_0 - T_1)/3 with u = (5 - 6 sqrt5)/45 "
   "(the two vertex-star orbit types only): neither is the Cartan ray")
o16 = ORB[16]
a, b, c = o16["rep"]
nbr = {x: [y for y in range(20) if adj[x][y]] for x in range(20)}
ok(any(set(nbr[x]) == {a, b, c} for x in range(20)) and o16["dist"] == (2, 2, 2) and len(o16["terms"]) == 20,
   "E3: orbit 16 = the edge-neighbour triangles {n1(x), n2(x), n3(x)} of the 20 faces (tau, the oriented "
   "dodecahedral vertex star): u = 1/3, stabiliser so(3) (C5)")
print(f"[{time.time() - T0:.1f}s] Part E done")

# ============================================================================ Part F: combinations
# a T_O + b T_O' reaches the Cartan ray iff a alpha_O (u_O - 1) + b alpha_O' (u_O' - 1) = 0 (one Q(sqrt5) condition)
A16, A19 = ORB[16]["ab"][0], ORB[19]["ab"][0]
ratio = -(A16 * (ORB[16]["u"] - Q5(1))) * (A19 * (ORB[19]["u"] - Q5(1))).inverse()
cC = comb(A16, comb(Q5(1), c_vol, kap * ORB[16]["u"], c_om), A19 * ratio, comb(Q5(1), c_vol, kap * ORB[19]["u"], c_om))
pc = pencil_coords(cC)
ok(pc is not None and u_of(*pc) == Q5(1) and stab_dim(cC) == 8,
   f"F1: r(T_16 + b T_19) is the Cartan ray exactly for b = {ratio} (irrational), and its stabiliser is g3' (dim 8)")
ok(not ratio.is_rational(), "F2: the two axial orbit forms reach c_C only with an irrational relative weight")
NZ = [i for i, o in enumerate(ORB) if o["u"] != "zero"]
RAT = []
for i, j in itertools.combinations(NZ, 2):
    if ORB[i]["u"] == ORB[j]["u"]:
        continue                                  # same ray: every combination stays on it (u != 1), never c_C
    ai, aj = ORB[i]["ab"][0], ORB[j]["ab"][0]
    rho = -(ai * (ORB[i]["u"] - Q5(1))) * (aj * (ORB[j]["u"] - Q5(1))).inverse()
    if rho.is_rational():
        RAT.append((i, j, rho.a))
print(f"    two-orbit combinations T_i + rho T_j on the Cartan ray with rational rho: {RAT}")
RAT_EXPECT = [(4, 10, Fr(-5, 8)), (4, 12, Fr(5, 8)), (4, 19, Fr(-5, 4)), (4, 20, Fr(-5, 4)), (5, 10, Fr(-5, 8)),
              (5, 12, Fr(5, 8)), (5, 19, Fr(-5, 4)), (5, 20, Fr(-5, 4)), (10, 19, Fr(-2)), (10, 20, Fr(-2)),
              (12, 19, Fr(2)), (12, 20, Fr(2)), (16, 17, Fr(1, 5))]
ok(RAT == RAT_EXPECT, "F3: of the 153 pairs of nonzero orbit forms, exactly 13 reach the Cartan ray with a RATIONAL "
                      "relative weight rho (T_i + rho T_j, orientation: +1 on each orbit's lexicographically first "
                      "triple): the 12 pairs with distinct u inside {4, 5, 10, 12, 19, 20} and the pair (16, 17), "
                      "rho = 1/5")
PHIm6 = Q5(9, -4)
ok(PHIm6 * (PHI ** 6) == Q5(1), "F4a: phi^-6 = 9 - 4 sqrt5")
RU = [i for i in NZ if ORB[i]["u"].is_rational()]
ok(RU == [4, 5, 10, 12, 16, 17, 19, 20], "F4b: u is rational exactly for orbits 4, 5, 10, 12 (u = -1/9, -1/9, 1/9, "
                                         "1/9), 16 (1/3), 17 (-1/9), 19, 20 (-1/3)")
ok(all((ORB[i]["ab"][0] * PHIm6.inverse()).is_rational() for i in (4, 5, 10, 12, 19, 20)) and
   all((ORB[i]["ab"][0] * (S5 * PHIm6).inverse()).is_rational() for i in (16, 17)),
   "F4c: alpha_O lies in Q phi^-6 for O in {4, 5, 10, 12, 19, 20} and in Q sqrt5 phi^-6 for O in {16, 17}: a rational "
   "weight reaches c_C exactly when both u are rational and both alpha lie in one class (F3 is this rule)")


def lin(pairs):
    T = {}
    for j, w in pairs:
        for t_, sg in ORB[j]["terms"].items():
            T[t_] = T.get(t_, Fr(0)) + Fr(w) * sg
    return T


for nm, pairs in (("5 T_16 + T_17 (5 tau + T_17)", [(16, 5), (17, 1)]), ("T_10 - 2 T_19", [(10, 1), (19, -2)])):
    rr = restrict(lin(pairs))
    pc = pencil_coords(rr)
    ok(pc is not None and u_of(*pc) == Q5(1) and stab_dim(rr) == 8,
       f"F5[{nm}]: computed directly from the integer 3-form on R^20: its restriction to K is the Cartan ray "
       f"(u = 1) and its so(K)-stabiliser is g3' (dim 8, exact)")
print(f"[{time.time() - T0:.1f}s] Part F done")

print(f"PASS s4.native_3forms_colour_pencil: {len(CHECKS)} named checks ({len(set(CHECKS))} distinct), "
      f"{time.time() - T0:.1f} s")
print("  exact: the 21 A5-orbit 3-forms on the face space (a basis of all A5-invariant 3-forms) restrict to K = 3'+5")
print("         inside the pencil <c_vol, c_om>; 3 restrict to 0, the other 18 to 12 rays with u = t/kappa in")
print("         {+-1/9, +-sqrt5/9, +-phi^3/9, +-phi^-3/9, (1-2sqrt5)/9, (1+2sqrt5)/9, +-1/3}: none is the Cartan ray")
print("         (u = 1), c_vol or c_om; each has stabiliser exactly so(3)_rot;")
print("  exact: P-even forms and pointwise products with equivariant dressing restrict to 0; theta_1, theta_2 and the")
print("         neighbour triangle tau give u = -11sqrt5/45, (5-6sqrt5)/45, 1/3;")
print("  exact: the native forms span the whole pencil (rank 2); c_C is the restriction of no single orbit form, and of")
print("         exactly 13 rational two-orbit combinations (e.g. 5 tau + T_17, T_10 - 2 T_19), each a declared choice.")
