#!/usr/bin/env python3
"""Certificate for s1.hopf_h64_cap_degree1 (P1.4k: degree 1 on the H64 cap/anti-cap codes, compact torus).

Question (P1.4j's next attempt).  Under Q55's compact gauge torus U(1)^12 the only H64 codes that can feed the charged
Hopf sheets n = +-2, +-4 are the 24 cap/anti-cap codes (stabiliser C5), under a grading that puts the code's charge on
its centre c(x).  At degree 1 in the source: does a link-free local coupling psi_n(c(x))^dagger y_x exist, or only
link-dependent ones?  What is the whole space at low link order?

Exact, executed here (every phase is zeta^k, zeta = exp(2 pi i/10), stored as k mod 10; the character sum is reduced
exactly in Z[zeta]; permutations are integer tuples):
  A. imported native builds: P1.4j's certificate passes (it re-runs P1.4i's exact 2I build).
  B. Q55's sheets as monomial 2I-representations: g q_j = q_{g.j} z^{s(g,j)}, L_g delta_j = zeta^{n s(g,j)} delta_{g.j}
     (V_n = {f : f(q z^k) = zeta^{-nk} f(q)}).  s is a cocycle, -1 acts trivially on even sheets, and the stabiliser of
     every base point acts on the fibre of V_n (n = +-2, +-4) by a faithful character of C5.  The A5 action on the link
     field that keeps Q55's L_n(a) covariant is the pure edge permutation.
  C. identification: all 120 isomorphisms phi from the engine's rotation group onto 2I/{+-1}; for each, the two A5-set
     isomorphisms beta: vertices -> base points; exactly half carry the icosahedron's adjacency to Q55's base graph.
     The cap centre map x -> beta(c(x)) is A5-equivariant.
  D. Mackey: dim Hom_A5(C[cap], V_n) = dim Hom_A5(C[anti-cap], V_n) = 2 for n = +-2, +-4, by two methods (orbit
     holonomy on B x B; the character sum in Z[zeta]).  Every such map sends x to the neighbour shell N(c) and the
     antipodal-neighbour shell N(-c) of its centre, one line each, and vanishes at c(x) and -c(x).
  E. OBSTRUCTION: no non-zero link-free degree-1 coupling (linear or antilinear) of H64 into any sheet +-2, +-4, for
     every A5-covariant code-monomial grading and every integral sheet shift c_n.
  F. link-dressed couplings of the centre grading, link order <= 2: gauge covariant iff Q = n and c_n = 0; one link
     (to N(c)): a unique line; two links (to N(-c)): a plane (two A5-orbits of paths) whose vacuum restriction has
     rank 1; the vacuum (a = 0) restriction of every covariant coupling lies in D's space, and all of D is reached.
     Under each of P1.4j's 8 charge pairs every sheet gets exactly one channel.
Exits non-zero on any failure.
"""
import contextlib
import io
import itertools
import runpy
import sys
import time
from pathlib import Path

T0 = time.time()
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from cathedral_engine import geometry as G          # noqa: E402

NCHK = 0
FAILS = []


def check(cond, msg):
    global NCHK
    NCHK += 1
    print(("  ok   " if cond else "  FAIL ") + msg)
    if not cond:
        FAILS.append(msg)


# ------------------------------------------------------------------------------------------- A. imported builds
print("A. imported native builds")
P14J = ROOT / "claude_team/results/2026-12-13_s1_hopf_h64_weight_classes/certificate.py"
with contextlib.redirect_stdout(io.StringIO()):
    J = runpy.run_path(str(P14J), run_name="p14j_import")
check(not J["FAILS"], f"A1: P1.4j's certificate reports no failures ({J['NCHK']} checks; it re-runs P1.4i's 2I build)")
G14 = J["G14"]
check(not G14["FAILS"], "A2: the nested P1.4i build (archived 2I, exact icosians, Hopf fibre <z>) reports no failures")
multA = G14["multA"]
REPS, CID, PERMQ = G14["REPS"], G14["CID"], G14["PERM"]
INV, ZPOS, HOP, NBQ = G14["INV"], G14["ZPOS"], G14["HOP"], G14["NB"]
ONE, MONE = G14["ONE"], G14["MONE"]
VPERM, CPERM, CODES, CORB, CENTRE, ANTIV = J["VPERM"], J["CPERM"], J["CODES"], J["CORB"], J["CENTRE"], J["ANTI"]
NF = J["NF"]
N = 120
E12 = tuple(range(12))
SHEETS = (2, -2, 4, -4)
MUL = [[int(multA[g, h]) for h in range(N)] for g in range(N)]

# ------------------------------------------------------------------------------------------- B. sheets and links
print("B. Q55's charged sheets as monomial 2I-representations; fibre characters; A5 on the link field")
S = [[None] * 12 for _ in range(N)]
okz = True
for g in range(N):
    for j in range(12):
        x = MUL[g][REPS[j]]
        i = CID[x]
        u = MUL[INV[REPS[i]]][x]                     # q_i^-1 g q_j, must lie in the fibre <z>
        okz &= (u in ZPOS) and i == PERMQ[g][j]
        S[g][j] = ZPOS.get(u)
check(okz, "B1: g q_j = q_{g.j} z^s(g,j), s in Z/10, for all 120 x 12 pairs (Q55's coset frame)")
check(all((S[MUL[g][h]][j] - S[g][PERMQ[h][j]] - S[h][j]) % 10 == 0
          for g in range(N) for h in range(N) for j in range(12)),
      "B2: s(gh, j) = s(g, h.j) + s(h, j) mod 10 (172800 triples): L_g delta_j = zeta^{n s(g,j)} delta_{g.j} is a "
      "representation on every sheet V_n (it is Ind_<z> chi_n)")
check(all(S[MONE][j] == 5 and S[ONE][j] == 0 for j in range(12)),
      "B3: s(-1, j) = 5: -1 acts by zeta^{5n} = 1 on the even sheets, so V_{+-2}, V_{+-4} are A5-modules")
FIB = True
for j in range(12):
    stab = [g for g in range(N) if PERMQ[g][j] == j]
    FIB &= len(stab) == 10 and sorted(S[g][j] for g in stab) == list(range(10))
    for n in SHEETS:
        FIB &= sorted(g for g in stab if (n * S[g][j]) % 10 == 0) == sorted([ONE, MONE])
check(FIB, "B4: the stabiliser of every base point j in 2I is q_j<z>q_j^-1 (s(., j) runs over Z/10), and on V_n, "
      "n = +-2, +-4, only +-1 act trivially on the fibre at j: Stab_A5(j) = C5 acts on that fibre FAITHFULLY")
LINK = True
for g in range(N):
    for (i, j), ts in HOP.items():
        moved = sorted((t + S[g][j] - S[g][i]) % 10 for t in ts)
        LINK &= sorted(HOP.get((PERMQ[g][i], PERMQ[g][j]), [])) == moved
check(LINK and len(HOP) == 72,
      "B5: HOP(g.i, g.j) = {t + s(g,j) - s(g,i)} as multisets, for all g and all 72 hopping pairs (60 directed edges, "
      "12 fibre loops): L_g A_n L_g^-1 = A_n with A_n(i,j) = sum_t zeta^{-nt}, hence L_g L_n(a) L_g^-1 = L_n(g.a) with "
      "(g.a)_{g.i, g.j} = a_ij -- the A5 action on Q55's link field is the pure edge permutation, on every sheet")

# ------------------------------------------------------------------------------------------- C. identification
print("C. the engine's rotation group and vertices identified with 2I/{+-1} and the Hopf base points")


def comp(p, r):                                      # (p o r)(i) = p(r(i))
    return tuple(p[x] for x in r)


def order(p):
    k, q = 1, p
    while q != E12:
        q, k = comp(p, q), k + 1
    return k


A5V = sorted(set(VPERM))
A5Q = sorted(set(PERMQ))
ga = next(p for p in A5V if order(p) == 2)
gb = next(p for p in A5V if order(p) == 3 and order(comp(ga, p)) == 5)


def bfs_iso(a2, b2):
    phi, front = {E12: E12}, [E12]
    while front:
        nxt = []
        for x in front:
            for g, g2 in ((ga, a2), (gb, b2)):
                y, y2 = comp(x, g), comp(phi[x], g2)
                if y in phi:
                    if phi[y] != y2:
                        return None
                else:
                    phi[y] = y2
                    nxt.append(y)
        front = nxt
    return phi


ISOS = []
for a2 in A5Q:
    if order(a2) == 2:
        for b2 in A5Q:
            if order(b2) == 3 and order(comp(a2, b2)) == 5:
                phi = bfs_iso(a2, b2)
                if phi is not None and len(phi) == 60 and len(set(phi.values())) == 60:
                    ISOS.append(phi)
check(len(ISOS) == 120, f"C1: exactly {len(ISOS)} = |Aut A5| isomorphisms engine rotations -> 2I/{{+-1}} "
      "(BFS on <a, b | a^2, b^3, (ab)^5>, consistent on every generator step)")
ADJ = G.icosahedron()["vertex_adjacency"]
NBV = {v: sorted(u for u in range(12) if ADJ[v][u]) for v in range(12)}
check(all(len(NBV[v]) == 5 for v in range(12)), "C2: the engine icosahedron's vertex adjacency is 5-regular")
PAIRS = []
for phi in ISOS:
    st0 = [p for p in A5V if p[0] == 0]
    fixed = [q for q in range(12) if all(phi[p][q] == q for p in st0)]
    for b0 in fixed:
        beta = {}
        okb = True
        for p in A5V:
            v, q = p[0], phi[p][b0]
            okb &= beta.setdefault(v, q) == q
        okb &= sorted(beta.values()) == list(range(12))
        okb &= all(beta[p[v]] == phi[p][beta[v]] for p in A5V for v in range(12))
        adj = all((beta[u] in NBQ[beta[v]]) == (u in NBV[v]) for v in range(12) for u in range(12))
        PAIRS.append((phi, beta, okb, adj, len(fixed)))
check(all(pr[2] and pr[4] == 2 for pr in PAIRS) and len(PAIRS) == 240,
      "C3: for each phi, Stab(vertex 0) fixes exactly 2 base points, and each gives an A5-set isomorphism beta "
      "(well defined, bijective, beta(p.v) = phi(p).beta(v) for all 60 x 12): 240 pairs (phi, beta)")
NADJ = sum(1 for pr in PAIRS if pr[3])
PHI, BETA = next((pr[0], pr[1]) for pr in PAIRS if pr[3])


def inv_perm(p):
    out = [0] * 12
    for i, x in enumerate(p):
        out[x] = i
    return tuple(out)


ANTIQ = {}
for q in range(12):
    st = [p for p in A5Q if p[q] == q]
    ANTIQ[q] = next(r for r in range(12) if r != q and all(p[r] == r for p in st))
CLASSQ = {p: frozenset(comp(comp(h, p), inv_perm(h)) for h in A5Q) for p in A5Q}
PHIINV = {v: k for k, v in PHI.items()}
D2OK, OUTER = True, True
for phi, beta, okb, adj, nf in PAIRS:
    if not adj:
        D2OK &= all((beta[u] in NBQ[ANTIQ[beta[v]]]) == (u in NBV[v]) for v in range(12) for u in range(12))
    alpha_inner = all(phi[PHIINV[p]] in CLASSQ[p] for p in A5Q)
    OUTER &= alpha_inner == adj
check(NADJ == 120 and D2OK and OUTER,
      f"C4: {NADJ} of the 240 carry the icosahedron's edges onto Q55's base graph, the other 120 onto its distance-2 "
      "graph N(-q); the split is inner vs outer: phi' o phi^-1 preserves every conjugacy class of 2I/{+-1} exactly for "
      "the adjacency-preserving pairs")
check(all(PHI[comp(p, r)] == comp(PHI[p], PHI[r]) for p in A5V for r in A5V),
      "C5: the chosen phi is a homomorphism on all 3600 pairs")
check(all(BETA[ANTIV[v]] == ANTIQ[BETA[v]] for v in range(12)),
      "C6: beta carries the antipode -v to the other fixed point of Stab(beta(v)) (call it -q)")
CAPO = next(O for O in CORB if len(O) == 12 and NF[O[0]] == {5})
ANTO = next(O for O in CORB if len(O) == 12 and NF[O[0]] == {0})
CQ = {x: BETA[CENTRE[x]] for x in CAPO + ANTO}
VIDX = {p: k for k, p in enumerate(VPERM)}
check(all(CQ[CPERM[k][x]] == PHI[VPERM[k]][CQ[x]] for k in range(60) for x in CQ)
      and sorted(CQ[x] for x in CAPO) == list(range(12)) and sorted(CQ[x] for x in ANTO) == list(range(12)),
      "C7: x -> beta(c(x)) is an A5-equivariant bijection from each of the cap and anti-cap orbits onto the 12 base "
      "points, so C[cap] = C[anti-cap] = C[B] (permutation module) with the centre as the base point")
check(all(set(BETA[v] for v in CODES[x]) - {CQ[x]} == set(NBQ[CQ[x]]) for x in CAPO)
      and all(set(BETA[v] for v in CODES[x]) - {CQ[x]} == set(NBQ[ANTIQ[CQ[x]]]) for x in ANTO),
      "C8: (adjacency-preserving beta) a cap code is its centre plus the centre's 5 Hopf neighbours N(c); an anti-cap "
      "code is its centre plus N(-c)")

# ------------------------------------------------------------------------------------------- D. Mackey
print("D. Mackey / Frobenius: Hom_A5(C[cap], V_n) and its support")
LIFT = {}
for g in range(N):
    LIFT.setdefault(PERMQ[g], g)
GENS = list(range(N))


def monomial_system(items, act):
    """Unknowns t[item]; relations t[item'] = zeta^k t[item] for (item', k) = act(g, item), all g in 2I.
    Returns the list of components: a dict item -> phase exponent (consistent: one free coefficient) or None (a
    non-trivial holonomy forces the component to zero)."""
    seen, comps = set(), []
    for it0 in items:
        if it0 in seen:
            continue
        ph, stack, cons = {it0: 0}, [it0], True
        while stack:
            it = stack.pop()
            for g in GENS:
                it2, k = act(g, it)
                val = (ph[it] + k) % 10
                if it2 in ph:
                    cons &= ph[it2] == val
                else:
                    ph[it2] = val
                    stack.append(it2)
        seen |= set(ph)
        comps.append((ph, cons))
    return comps


def reduce_z10(c):
    """c[k] = coefficient of zeta^k (k mod 10) -> coordinates in the Q-basis 1, zeta, zeta^2, zeta^3 of Q(zeta_10)."""
    d = [c[k] - c[k + 5] for k in range(5)]                   # zeta^5 = -1
    return (d[0] - d[4], d[1] + d[4], d[2] - d[4], d[3] + d[4])  # zeta^4 = zeta^3 - zeta^2 + zeta - 1


SHELL_N = {(i, j) for j in range(12) for i in NBQ[j]}
SHELL_A = {(i, j) for j in range(12) for i in NBQ[ANTIQ[j]]}
HOMC = {}
for n in SHEETS:
    comps = monomial_system([(i, j) for i in range(12) for j in range(12)],
                            lambda g, it, n=n: ((PERMQ[g][it[0]], PERMQ[g][it[1]]), n * S[g][it[0]]))
    good = [ph for ph, cons in comps if cons]
    bad = [ph for ph, cons in comps if not cons]
    HOMC[n] = good
    check(len(good) == 2 and sorted(len(ph) for ph, _ in comps) == [12, 12, 60, 60],
          f"D1[n={n:+d}]: the 144 entries T_ij fall into 4 A5-orbits (12, 12, 60, 60); exactly 2 have trivial "
          "holonomy: dim Hom_A5(C[B], V_n) = 2")
    check(sorted(map(frozenset, good)) == sorted([frozenset(SHELL_N), frozenset(SHELL_A)])
          and all(set(ph) <= {(j, j) for j in range(12)} | {(ANTIQ[j], j) for j in range(12)} for ph in bad),
          f"D2[n={n:+d}]: the two free lines live on the neighbour shell N(c) and the antipodal shell N(-c); the "
          "orbits at c and at -c have non-trivial holonomy (the C5 fibre character): every equivariant map vanishes there")
    tot = [0] * 10
    for p, g in LIFT.items():
        fixB = sum(1 for j in range(12) if p[j] == j)
        for j in range(12):
            if p[j] == j:
                tot[(-n * S[g][j]) % 10] += fixB
    check(reduce_z10(tot) == (120, 0, 0, 0),
          f"D3[n={n:+d}]: sum_g chi_C[B](g) conj(chi_V_n(g)) = 120 exactly in Z[zeta]: <C[B], V_n> = 2 (second method)")
    for name, orb in (("cap", CAPO), ("anti-cap", ANTO)):
        LIFTK = [LIFT[PHI[VPERM[k]]] for k in range(60)]
        seen, ncons, sizes = set(), 0, []
        for it0 in [(i, x) for i in range(12) for x in orb]:
            if it0 in seen:
                continue
            ph, stack, cons = {it0: 0}, [it0], True
            while stack:
                i, x = stack.pop()
                for k in range(60):
                    it2 = (PHI[VPERM[k]][i], CPERM[k][x])
                    val = (ph[(i, x)] + n * S[LIFTK[k]][i]) % 10
                    if it2 in ph:
                        cons &= ph[it2] == val
                    else:
                        ph[it2] = val
                        stack.append(it2)
            seen |= set(ph)
            sizes.append(len(ph))
            ncons += cons
        check(ncons == 2 and sorted(sizes) == [12, 12, 60, 60],
              f"D4[n={n:+d}, {name}]: directly on the engine's codes (CPERM) with the sheet action through phi: "
              "dim Hom_A5(C[" + name + "], V_n) = 2 (same orbit/holonomy pattern; antilinear ybar-maps: same count, "
              "the conjugate of a permutation module being itself)")

# ------------------------------------------------------------------------------------------- E. link-free obstruction
print("E. OBSTRUCTION: no link-free degree-1 coupling of H64 into the charged sheets (any code-monomial grading)")
for O in CORB:
    x0 = O[0]
    stq = [PHI[VPERM[k]] for k in range(60) if CPERM[k][x0] == x0]
    fixedq = [q for q in range(12) if all(p[q] == q for p in stq)]
    want = sorted([CQ[x0], ANTIQ[CQ[x0]]]) if len(O) == 12 else []
    check(sorted(fixedq) == want,
          f"E1[orbit {len(O)}, |Stab| {len(stq)}]: Stab(x0) fixes base points {sorted(fixedq)} "
          + ("= {c(x0), -c(x0)}" if len(O) == 12 else "(none: C3 acts freely on the 12 base points)"))
    loc = True
    for n in SHEETS:
        for cn in range(-3, 4):
            for q in range(12):
                w = tuple(n * (r == q) + cn for r in range(12))
                inv = all(tuple(w[p.index(r)] for r in range(12)) == w for p in stq)
                loc &= inv == (q in fixedq)
    check(loc, f"E2[orbit {len(O)}]: the matter weight n e_q + c_n 1 (n = +-2, +-4, |c_n| <= 3) is Stab(x0)-fixed iff q "
          "is fixed: torus invariance of psi_n(q)^dag y_x0 forces w(x0) = n e_q + c_n 1, and covariance of w then puts q "
          "in that fixed set")
    kill = all(any((n * S[LIFT[p]][q]) % 10 != 0 for p in stq) for q in fixedq for n in SHEETS)
    check(kill, f"E3[orbit {len(O)}]: at every such q (if any) some element of Stab(x0) acts on the fibre of V_n by "
          "zeta^k != 1 while fixing y_x0 (and ybar_x0): the coefficient of psi_n(q)^dag y_x0 is forced to 0")
ROB = True
for phi, beta, okb, adj, nf in PAIRS:
    for O in CORB:
        x0 = O[0]
        stq = [phi[VPERM[k]] for k in range(60) if CPERM[k][x0] == x0]
        fq = [q for q in range(12) if all(p[q] == q for p in stq)]
        ROB &= (sorted(fq) == sorted([beta[CENTRE[x0]], ANTIQ[beta[CENTRE[x0]]]])) if len(O) == 12 else fq == []
        ROB &= all(any((n * S[LIFT[p]][q]) % 10 != 0 for p in stq) for q in fq for n in SHEETS)
check(ROB, "E4: E1-E3 hold verbatim for all 240 identifications (phi, beta), not only the chosen one")

# ------------------------------------------------------------------------------------------- F. link-dressed
print("F. link-dressed couplings of the centre grading w(x) = Q e_c(x), link order <= 2")
ONE_LINK = sorted((j, v) for j in range(12) for v in NBQ[j])
TWO_LINK = sorted((j, u, v) for j in range(12) for u in NBQ[j] for v in NBQ[u] if v != j and v not in NBQ[j])
check(len(ONE_LINK) == 60 and len(TWO_LINK) == 120
      and all(v in NBQ[ANTIQ[j]] for (j, u, v) in TWO_LINK)
      and all(sum(1 for (j2, u, v2) in TWO_LINK if (j2, v2) == (j, v)) == 2 for j in range(12) for v in NBQ[ANTIQ[j]]),
      "F1: 60 one-link paths c -> v (v in N(c)); 120 two-link paths c -> u -> v, all ending in N(-c), exactly 2 per "
      "endpoint (the two common neighbours)")
GAUGE = True
for (j, v) in ONE_LINK:
    for Q in SHEETS:
        for n in SHEETS:
            for cn in range(-3, 4):
                wt = [0] * 12
                wt[j] += Q                                    # source y_x at its centre
                wt[v] += n
                wt[j] -= n                                    # exp(i n a_vj): weight n(e_v - e_j)
                wt[v] -= n                                    # psi_n(v)^dagger
                wt = [c - cn for c in wt]                     # sheet shift c_n (1, ..., 1)
                GAUGE &= (all(c == 0 for c in wt)) == (Q == n and cn == 0)
check(GAUGE, "F2: psi_n(v)^dag exp(i n a_vc) y_x is U(1)^12-invariant iff Q = n and c_n = 0 (all Q, n in {+-2, +-4}, "
      "|c_n| <= 3); the same weight count holds along any path (link monomials have weight sum 0)")
CH = True
for Qc, Qa in [(a, b) for a in (2, -2) for b in (4, -4)] + [(a, b) for a in (4, -4) for b in (2, -2)]:
    for n in SHEETS:
        chans = [(orb, e) for orb, Q in (("cap", Qc), ("anti", Qa)) for e in (1, -1) if e * Q == n]
        CH &= len(chans) == 1
check(CH, "F3: under each of P1.4j's 8 charge pairs (Q_cap, Q_anti) every sheet n = +-2, +-4 gets exactly one "
      "channel (one orbit, through y or through ybar)")
for n in SHEETS:
    c1 = monomial_system(ONE_LINK, lambda g, it, n=n: ((PERMQ[g][it[0]], PERMQ[g][it[1]]), n * S[g][it[1]]))
    c2 = monomial_system(TWO_LINK, lambda g, it, n=n: (tuple(PERMQ[g][t] for t in it), n * S[g][it[2]]))
    g1 = [ph for ph, cons in c1 if cons]
    g2 = [ph for ph, cons in c2 if cons]
    check(len(c1) == 1 and len(g1) == 1 and len(c2) == 2 and len(g2) == 2,
          f"F4[n={n:+d}]: A5 acts simply transitively on the one-link paths (one free coefficient: a unique line) and "
          "freely on the two-link paths with 2 orbits (two free coefficients: a plane); no holonomy obstruction")
    hn = next(ph for ph in HOMC[n] if set(ph) == SHELL_N)
    ha = next(ph for ph in HOMC[n] if set(ph) == SHELL_A)
    d1 = {(g1[0][(j, v)] - hn[(v, j)]) % 10 for (j, v) in ONE_LINK}
    d2 = [{(ph[(j, u, v)] - ha[(v, j)]) % 10 for (j, u, v) in ph} for ph in g2]
    one_each = all(sum(1 for (j2, u, v2) in ph if (j2, v2) == (j, v)) == 1 for ph in g2
                   for j in range(12) for v in NBQ[ANTIQ[j]])
    check(len(d1) == 1 and all(len(d) == 1 for d in d2) and one_each,
          f"F5[n={n:+d}]: at the vacuum a = 0 the one-link line restricts to D's N(c) line, and each two-link orbit "
          "(one path per endpoint) restricts to D's N(-c) line: the vacuum restriction (link order <= 2) -> "
          "Hom_A5(C[B], V_n) is onto (rank 2) with a 1-dim kernel (the difference of the two path orbits)")

print()
print(f"{NCHK} checks, {len(FAILS)} failures, {time.time() - T0:.1f} s")
if FAILS:
    print("FAILED:", *FAILS, sep="\n  ")
    sys.exit(1)
print("PASS (executed): degree 1 on the H64 cap/anti-cap codes under the compact torus.  Every A5-equivariant map "
      "C[cap] -> V_n (n = +-2, +-4) has dimension-2 freedom and vanishes at the centre and its antipode, because C5 acts "
      "faithfully on the fibre there.  Hence no link-free coupling of H64 into the charged sheets exists for ANY "
      "code-monomial grading and any sheet shift; with the centre grading the couplings exist only link-dressed: one "
      "link to N(c) (a unique line per sheet), two links to N(-c) (a plane), gauge covariant iff Q = n and c_n = 0.")
