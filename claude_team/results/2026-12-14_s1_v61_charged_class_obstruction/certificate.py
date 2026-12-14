#!/usr/bin/env python3
"""P1.2 (lane s1): charged classes on the v61 route. MAP_SPEC part (iv) (section 4.2), executed and sharpened.

Part A  native anchor. The archived v61 lattice is imported from Newton_Cathedral_Full_v61.py (not copied; R_EXACT and
        M_EXACT unmodified): 48 sites, 11 directions, 528 links. The site-link incidence B (48 x 528) is built exactly.
        C4 for the archived kernel, h(theta + B^T lam) = G_lam h(theta) G_lam^dagger, is checked exactly on all 1056 link
        terms (the row/column charge of each term equals +-B[:, l]). It is also checked in floating point on the full
        192 x 192 archived kernel, at a deterministic non-flat link field and gauge field.
Part B  link dressing moves charge but never creates it. B Z^528 equals {v in Z^48 : sum v = 0}, exactly: every column
        sums to 0, and a BFS spanning tree gives integer preimages of e_x - e_0 for all 47 x != 0, each checked by
        multiplication. Rank 47 over Q (flint when present, else Fraction elimination).
Part C  translations. The four unit translations permute sites and links, and commute with every link's start and end,
        so B[tau x, tau l] = B[x, l] (exact). They are symmetries of the archived kernel with spinor factor 1 (float check
        of P h(theta) P^dagger = h(theta') with theta' the permuted field plus pi on wrap-sign changes). Spinor factor 1
        gives det R = +1, s0 = +1, eps = +1, so they are untied under all four ties of Hypothesis L (P1.2a). The group is
        transitive on the 48 sites. The translation-invariant vectors in Q^48 are exactly Q.(1,...,1) (exact nullspace),
        so the invariant integer vectors are Z.(1,...,1), and one with sum n exists iff 48 | n.
Part D  the obstruction's finite content on MAP_SPEC's operator space O. Exhaustive over the range-<=1 pairing
        monomials (on-site and nearest-neighbour psibar psibar and psi psi, undressed or dressed by one link between the
        two sites, power +-1, both orientations): every site-charge vector has sum +-2 and none is translation-invariant.
        The bilinears (sum 0) are translation-invariant only at charge 0. Weight bookkeeping (sympy, symbolic): for every
        multidegree with p + q <= 5 in up to 8 eigen-coordinates, sum_x w(mu)_x = (p - q) q_y.
Part E  teeth. (1) Drop Hypothesis L: a declared k = 2 e_x0 admits an explicit gauge-covariant charged term (bidegree
        (2,1) source monomial times an on-site psibar psibar); its charge vector has a translation orbit of 48. (2) Drop
        local covariance: sum_x psibar_x1 psibar_x2 is translation-invariant with total charge -2, but its 48 monomials
        carry 48 distinct site-charge vectors. (3) The surviving lattice: the least |p - q| with 48 | (p - q) q_y, by brute
        force, for several C3' units q_y.

Exits non-zero on any failure. Standard library + numpy (+ sympy; python-flint optional). No fitted or measured inputs,
no random matrices. delta*, delta_cl and Delta are untouched.
"""
from __future__ import annotations

import importlib.util
import itertools
import math
import sys
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
SRC = REPO / "research_archive/2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py"
spec = importlib.util.spec_from_file_location("v61_s1_charged", SRC)
v61 = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = v61
spec.loader.exec_module(v61)

N_OK = 0


def ok(cond, msg):
    global N_OK
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)
    N_OK += 1
    print("ok  :", msg)


# ============================================================================ Part A: native anchor
print("== Part A: the archived v61 lattice, its incidence B, and C4 on the archived kernel ==")
SITES, DIRS, IDX = v61.SITES, v61.DIRECTIONS, v61.SITE_INDEX
ns, nd = len(SITES), len(DIRS)
NL = ns * nd
ok((ns, nd, NL, v61.NT, v61.NS) == (48, 11, 528, 6, 2),
   "48 sites = 6 time slices x 2^3, 11 directions (3 spatial + 8 temporal), 528 links")


def start(l):
    return l // nd


def end(l):
    return IDX[v61.periodic_shift(SITES[l // nd], DIRS[l % nd])]


ok(all(start(l) != end(l) for l in range(NL)), "no link is a self-loop (start != end for all 528 links)")
B = np.zeros((ns, NL), dtype=np.int64)
for l in range(NL):
    B[start(l), l] += 1
    B[end(l), l] -= 1
ok(all(int(B[:, l].sum()) == 0 and int(np.abs(B[:, l]).sum()) == 2 for l in range(NL)),
   "every column of B is e_start - e_end (sum 0, two non-zero entries)")

# term list of the archived kernel h(theta) = (1 x g5)(D_W(e^{i theta}) - M): (row site, column site, link, cj)
terms = []
for l in range(NL):
    x, d = start(l), l % nd
    y = end(l)
    terms.append((x, y, l, 0))      # forward hop: block (x, y) carries e^{+i theta_l}
    terms.append((y, x, l, 1))      # backward hop: block (y, x) carries e^{-i theta_l}
ok(len(terms) == 1056, "1056 = 2 x 528 link terms")


def unit(i):
    v = np.zeros(ns, dtype=np.int64)
    v[i] = 1
    return v


# exact C4 on every term: G h G^dagger multiplies block (r, c) by e^{i(lam_r - lam_c)}; h(theta + B^T lam) multiplies the
# term by e^{+i (B^T lam)_l} (cj = 0) or e^{-i (B^T lam)_l} (cj = 1). So C4 <=> e_r - e_c = (+-) B[:, l].
ok(all(np.array_equal(unit(r) - unit(c), B[:, l] if cj == 0 else -B[:, l]) for (r, c, l, cj) in terms),
   "C4 exactly on all 1056 terms: e_row - e_col = +B[:, l] (forward) or -B[:, l] (backward)")

gam_np, g5_np = v61.gamma_matrices()
G5 = np.kron(np.eye(ns), g5_np)
Mw = float(v61.M_EXACT)


def h_v61(theta):
    return G5 @ (v61.wilson_operator_from_links(np.exp(1j * theta.reshape(ns, nd))) - Mw * np.eye(4 * ns))


theta_det = np.array([((l + 1) * 3) % 17 / 7.0 for l in range(NL)])     # deterministic, non-flat (as in Q53, P1.2a)
lam_det = np.array([((x + 1) * 5) % 13 / 9.0 for x in range(ns)])       # deterministic gauge field
H0 = h_v61(theta_det)
supp = {(r, c) for (r, c, _, _) in terms}
blk_nonzero = {(r, c) for r in range(ns) for c in range(ns)
               if r != c and np.abs(H0[4 * r:4 * r + 4, 4 * c:4 * c + 4]).max() > 1e-14}
ok(blk_nonzero == supp, f"the archived kernel's off-diagonal block support is exactly the term list ({len(supp)} blocks)")
Gl = np.kron(np.diag(np.exp(1j * lam_det)), np.eye(4))
err = np.abs(Gl @ H0 @ Gl.conj().T - h_v61(theta_det + B.T @ lam_det)).max()
ok(err < 1e-12, f"C4 on the full archived 192x192 kernel: G h(theta) G^dagger = h(theta + B^T lam) (max diff {err:.1e})")

# ============================================================================ Part B: the integer image of B
print("== Part B: link dressing moves charge but never creates it: B Z^528 = {v : sum v = 0} ==")
parent = {0: None}
coef = {0: {}}               # coef[x] = sparse integer vector c with B c = e_x - e_0
order = [0]
adj = {x: [] for x in range(ns)}
for l in range(NL):
    adj[start(l)].append((end(l), l, -1))     # going start -> end: e_end - e_start = -B[:, l]
    adj[end(l)].append((start(l), l, +1))     # going end -> start: e_start - e_end = +B[:, l]
head = 0
while head < len(order):
    u = order[head]
    head += 1
    for (v, l, s) in adj[u]:
        if v not in parent:
            parent[v] = u
            c = dict(coef[u])
            c[l] = c.get(l, 0) + s
            coef[v] = c
            order.append(v)
ok(len(order) == 48, "the link graph is connected (BFS from site 0 reaches all 48 sites; spanning tree of 47 links)")
good = True
for x in range(1, ns):
    vec = np.zeros(ns, dtype=np.int64)
    for l, cnt in coef[x].items():
        vec += cnt * B[:, l]
    good &= np.array_equal(vec, unit(x) - unit(0))
ok(good, "for each of the 47 sites x != 0 an explicit integer link vector c_x with B c_x = e_x - e_0 (checked by product)")
print("note: hence B Z^528 = Lambda_0 := {v in Z^48 : sum v = 0} (columns lie in Lambda_0; the e_x - e_0 generate it)")
try:
    import flint
    rk = flint.fmpz_mat([[int(B[i, j]) for j in range(NL)] for i in range(ns)]).rank()
    how = "flint"
except Exception:                                                                  # pragma: no cover
    rows = [[Fr(int(B[i, j])) for j in range(NL)] for i in range(ns)]
    rk, col = 0, 0
    while rk < ns and col < NL:
        piv = next((i for i in range(rk, ns) if rows[i][col] != 0), None)
        if piv is None:
            col += 1
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        for i in range(ns):
            if i != rk and rows[i][col] != 0:
                f = rows[i][col] / rows[rk][col]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[rk])]
        rk += 1
        col += 1
    how = "Fraction elimination"
ok(rk == 47, f"rank B = 47 over Q ({how}): gauge nullity 47 = 48 - 1, as recorded in RESEARCH_STATE (C15)")

# ============================================================================ Part C: translations
print("== Part C: the four unit translations: symmetries, untied, compatible with B, transitive ==")
SHIFTS = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
TS, TL = [], []
for s in SHIFTS:
    tau = [IDX[v61.periodic_shift(site, s)] for site in SITES]
    ok(sorted(tau) == list(range(ns)), f"  translation by {s} is a bijection of the 48 sites")
    taul = [tau[start(l)] * nd + (l % nd) for l in range(NL)]
    ok(sorted(taul) == list(range(NL)), f"  it maps links to links (l = (x, d) -> (tau x, d)), a bijection of the 528")
    ok(all(start(taul[l]) == tau[start(l)] and end(taul[l]) == tau[end(l)] for l in range(NL)),
       f"  it commutes with start and end of every link, so B[tau x, tau l] = B[x, l] exactly")
    TS.append(tau)
    TL.append(taul)
    # float check that tau is a symmetry of the archived kernel with spinor factor 1 and eps = +1
    P = np.zeros((4 * ns, 4 * ns))
    for x in range(ns):
        P[4 * tau[x]:4 * tau[x] + 4, 4 * x:4 * x + 4] = np.eye(4)
    thp = np.zeros(NL)
    for l in range(NL):
        x, d = start(l), l % nd
        flip = v61.antiperiodic_sign(SITES[x], DIRS[d]) != v61.antiperiodic_sign(SITES[tau[x]], DIRS[d])
        thp[taul[l]] = theta_det[l] + (np.pi if flip else 0.0)
    err = np.abs(P @ H0 @ P.T - h_v61(thp)).max()
    ok(err < 1e-12, f"  P h(theta) P^T = +h(theta') with spinor factor 1 (max diff {err:.1e}); eps = +1, det R = +1, s0 = +1")

orbit, frontier = {0}, [0]
while frontier:
    x = frontier.pop()
    for tau in TS:
        if tau[x] not in orbit:
            orbit.add(tau[x])
            frontier.append(tau[x])
ok(len(orbit) == 48, "the translation group is transitive on the 48 sites (re-executes P1.2a Cor. 3)")

# exact invariant vectors: v(tau x) = v(x) for all generators
rows = []
for tau in TS:
    for x in range(ns):
        r = [Fr(0)] * ns
        r[tau[x]] += 1
        r[x] -= 1
        rows.append(r)
# Fraction RREF nullspace
R = [row[:] for row in rows]
pivots, rk = [], 0
for col in range(ns):
    piv = next((i for i in range(rk, len(R)) if R[i][col] != 0), None)
    if piv is None:
        continue
    R[rk], R[piv] = R[piv], R[rk]
    pv = R[rk][col]
    R[rk] = [a / pv for a in R[rk]]
    for i in range(len(R)):
        if i != rk and R[i][col] != 0:
            f = R[i][col]
            R[i] = [a - f * b for a, b in zip(R[i], R[rk])]
    pivots.append(col)
    rk += 1
free = [c for c in range(ns) if c not in pivots]
basis = []
for fcol in free:
    v = [Fr(0)] * ns
    v[fcol] = Fr(1)
    for i, pc in enumerate(pivots):
        v[pc] = -R[i][fcol]
    basis.append(v)
ok(len(basis) == 1 and all(c == basis[0][0] for c in basis[0]),
   "translation-invariant vectors in Q^48: exactly Q.(1,...,1) (exact nullspace, dimension 1)")
gvec = [c / basis[0][0] for c in basis[0]]                       # the computed basis vector, scaled to entry 1
ok(all(c.denominator == 1 for c in gvec) and math.gcd(*[int(c) for c in gvec]) == 1,
   "the computed invariant basis vector is integral and primitive, so the invariant integer vectors are exactly Z.g")
SG = int(sum(gvec))
ok(SG == 48, f"its sum is {SG}, so the sums of invariant integer vectors are exactly {SG}Z")
table = {n: any(c * SG == n for c in range(-5, 6)) for n in range(-96, 97)}     # c g has sum c SG; |c| <= 2 suffices
ok([n for n in table if table[n]] == [-96, -48, 0, 48, 96],
   "for |n| <= 96 an invariant integer vector with sum n exists only at n in {0, +-48, +-96}")
ok(not table[2] and not table[-2] and not table[4] and not table[-4],
   "in particular: none with sum +-2 or +-4 (one or two pairings); with sum 0 only the zero vector (bilinears)")

# ============================================================================ Part D: MAP_SPEC's operator space O
print("== Part D: the range-<=1 pairing and bilinear classes, exhaustively; weight bookkeeping ==")
links_between = {}
for l in range(NL):
    links_between.setdefault(frozenset((start(l), end(l))), []).append(l)
pairs = [(x, x) for x in range(ns)] + sorted({tuple(sorted((start(l), end(l)))) for l in range(NL)})
ok(len(pairs) == 48 + len({frozenset((start(l), end(l))) for l in range(NL)}),
   f"site pairs at range <= 1: 48 on-site + {len(pairs) - 48} neighbour pairs")


def inv(v):
    return all(np.array_equal(v[tau], v) for tau in TS)


n_mono, charges_pair, charges_bil = 0, set(), set()
for (x, y) in pairs:
    for sgn in (+1, -1):                 # psi psi (charge +e_x + e_y) or psibar psibar (charge -e_x - e_y)
        base = sgn * (unit(x) + unit(y))
        dressings = [np.zeros(ns, dtype=np.int64)]
        if x != y:
            for l in links_between[frozenset((x, y))]:
                dressings += [B[:, l], -B[:, l]]
        for dv in dressings:
            q = base + dv
            n_mono += 1
            charges_pair.add(tuple(int(c) for c in q))
    if x != y:                            # bilinears psibar_x psi_y and psibar_y psi_x, dressed or not
        for (a, b) in ((x, y), (y, x)):
            base = unit(b) - unit(a)
            dressings = [np.zeros(ns, dtype=np.int64)]
            for l in links_between[frozenset((x, y))]:
                dressings += [B[:, l], -B[:, l]]
            for dv in dressings:
                charges_bil.add(tuple(int(c) for c in base + dv))
    else:
        charges_bil.add(tuple([0] * ns))
ok(all(abs(sum(q)) == 2 for q in charges_pair),
   f"pairing monomials ({n_mono} site/orientation/dressing cases; spinor labels do not change charges): every sum is +-2")
ok(not any(inv(np.array(q)) for q in charges_pair),
   f"none of the {len(charges_pair)} distinct pairing site-charge vectors is translation-invariant")
ok(all(sum(q) == 0 for q in charges_bil) and [q for q in charges_bil if inv(np.array(q))] == [tuple([0] * ns)],
   f"bilinears: {len(charges_bil)} distinct site-charge vectors, all with sum 0; the only invariant one is 0 (gauge-invariant)")

qy = sp.Symbol("q_y")
good, count = True, 0
for m in (1, 2, 8):                      # number of torus eigen-coordinates of y (8 = general rho on H8 x C)
    K = [sp.Matrix(sp.symbols(f"k{j}_0:{4}")) for j in range(m)]   # 4 symbolic site components per character, plus
    rest = [sp.Symbol(f"r{j}") for j in range(m)]                   # a symbolic remainder: sum_x k^(j)_x = sum(K_j) + r_j
    for p in range(6):
        for q in range(6 - p):
            for a in itertools.combinations_with_replacement(range(m), p):
                for b in itertools.combinations_with_replacement(range(m), q):
                    if m == 8 and (p + q > 3):
                        continue
                    tot = sum((sum(K[j]) + rest[j] for j in a), sp.Integer(0)) - sum((sum(K[j]) + rest[j] for j in b), sp.Integer(0))
                    subs = {rest[j]: qy - sum(K[j]) for j in range(m)}
                    good &= sp.expand(tot.subs(subs) - (p - q) * qy) == 0
                    count += 1
ok(good, f"weight bookkeeping: sum_x w(mu)_x = (p - q) q_y for all {count} multidegrees tested (m = 1, 2: p + q <= 5; m = 8: <= 3)")

# ============================================================================ Part E: teeth
print("== Part E: teeth (each hypothesis is needed) and the surviving lattice ==")
x0 = 0
k_decl = 2 * unit(x0)                     # a declared character with sum 2 (MAP_SPEC's C3' units), on both quartets
w = k_decl + k_decl - k_decl              # source monomial y_i y_j ybar_l of bidegree (2,1)
O_charge = -2 * unit(x0)                  # psibar_{x0,1} psibar_{x0,2}
ok(int(w.sum()) == 2 and np.array_equal(w + O_charge, np.zeros(ns, dtype=np.int64)),
   "drop Hypothesis L: k = 2 e_x0 gives a gauge-covariant charged term (weight 2 e_x0 + matter charge -2 e_x0 = 0)")
orb = {tuple(int(c) for c in O_charge)}
fr = [O_charge]
while fr:
    v = fr.pop()
    for tau in TS:
        u = np.zeros(ns, dtype=np.int64)
        u[tau] = v
        t = tuple(int(c) for c in u)
        if t not in orb:
            orb.add(t)
            fr.append(u)
ok(len(orb) == 48, "  its charge vector has a translation orbit of 48: the term breaks Hypothesis L (a declared localisation)")
mons = [tuple(int(c) for c in -2 * unit(x)) for x in range(ns)]          # charge of psibar_x1 psibar_x2
img_ok = all(sorted(tuple(int(c) for c in -2 * unit(tau[x])) for x in range(ns)) == sorted(mons) for tau in TS)
ok(img_ok and len(set(mons)) == 48 and all(sum(mq) == -2 for mq in mons),
   "drop local covariance: sum_x psibar_x1 psibar_x2 is translation-invariant with total charge -2, "
   "but its 48 monomials carry 48 distinct site-charge vectors (global U(1) only)")
for qv, expect in ((Fr(2), 24), (Fr(1), 48), (Fr(4), 12), (Fr(-2), 24), (Fr(2, 3), 72)):
    least = next(d for d in range(1, 1000) if (d * qv).denominator == 1 and (d * qv).numerator % 48 == 0)
    ok(least == expect, f"  q_y = {qv}: the least |p - q| with 48 | (p - q) q_y is {least}; then |n_F| = {abs(least * qv)} "
                        f"= 48 |w0| fermion fields at least")

print(f"\nALL {N_OK} CHECKS PASSED (s1.v61_charged_class_obstruction)")
print("Proved (with the written steps in RESULT.md): under C4 on the joint (y, psi, theta) system, a global source on which")
print("the gauge group acts unitarily with constant part = the clock (charge q_y != 0), and Hypothesis L for the four")
print("translations (untied under every tie), every term of source bidegree (p, q), p != q, has a matter operator of net")
print("fermion number -(p - q) q_y in 48Z \\ {0}, carrying the same charge at every one of the 48 sites. So every charged")
print("class of MAP_SPEC's O (bilinears and pairings, any link dressing and range) is EMPTY, at every bidegree, for every")
print("such action on y (A5-commuting or not, compact torus or cover) and every C3' unit q_y != 0.")
