#!/usr/bin/env python3
"""s2.gate_a_orbit1_sector_balance -- certificate (P2.2, the dictionary slot of M).  Exits non-zero on failure.

Question (LEAD DIRECTIVE 2026-12-14 04:08 / 08:08): why is Q65's orbit 1 gamma-blind for EVERY lift?  Decide the identity
Tr(P_s E_b H3_D E_b P_s^T H3_D) = Tr(P_s H3_D P_s^T H3_D) for all 2^32 lifts from the per-pair blocks.

Part A  FACTORISATION.  Every lift is s_beta = f_beta o sigma_0 with f_beta(y) = y xor beta_{y >> 1}, an involution that
        flips the new bit 0 under control of the top five bits.  So O_D(beta) = <A o f_beta, B> with A = H3_D and
        B = sigma_0-transport of H3_D.
Part B  SECTOR FORM.  Split every image pair {2i, 2i+1} into the bit-0 Walsh sectors |+>, |->.  With the pair-local sector
        overlaps pp, mm, pm, mp (32 x 32 integer matrices built from A and B), exactly
            4 O_D(x) = sum_{i,j} [pp + x_i mp + x_j pm + x_i x_j mm]_{ij},   x_i = (-1)^{beta_i},
        and gamma acts on every pair-local overlap as the SECTOR SWAP pp <-> mm, pm <-> mp (all 768 classes).
Part C  THEOREM (the identity decided).  Hence
            4 (O_D - O_{gD})(x) = sum_{i != j} [(1 - x_i x_j)(pp - mm)_{ij} + (x_i - x_j)(mp - pm)_{ij}],
        and O_D = O_{gD} on all 2^32 lifts  <=>  (Q) (pp - mm)_{ij} = 0 for all i != j  and  (L) sum_j (mp - pm)_{ij} = 0
        for all i.  Equivalently the mixed blocks w_{ij} = T_{ij}(1,0) form a circulation (antisymmetric, divergence-free).
        The constant / linear / quadratic parts are checked against the multilinear coefficients of
        s2.gate_a_outer_class_lift_slot (recomputed here the same way).
Part D  CLASSIFICATION (all 768 classes).  (Q) holds EXACTLY on the 8 classes of orbit 1; there (L) holds pair by pair
        (mp = pm off the diagonal), so every pair-local overlap is gamma-fixed and w == 0.  No class carries a non-zero
        circulation.  The first differing order 400 / 200 / 160 / 8 is re-derived from the sector data.
Part E  DEAD ENDS, exact.  sigma_0 does NOT implement gamma on the carrier (sigma_0.H3_D != K H3_D K on every class) and
        never transports into N; no pair-local signed symmetry (Lambda or Lambda X_0, Lambda constant on lift pairs)
        realises gamma; no entrywise support disjointness; no single sector product vanishes on orbit 1.
        The Walsh support of H3_D is 10 weight-3 characters, one per complementary pair; sigma_0 carries it onto the
        gamma-support on 128 classes (16 whole Q24 orbits, 4 self-paired), orbit 1 among them: necessary, not sufficient.
Part F  P8.  The H3-H5 cross term is gamma-blind on every lift exactly where H3 is (orbit 1), so P8 follows.

Exact throughout: integer matrices (projectors x 60), Python integers.  No measured value, no fitted number; delta_star
and delta_cl do not enter.  --negative-control replaces gamma by the inner element I: the sector swap fails, exit 1.
"""
from __future__ import annotations

import sys
import time
from collections import Counter
from itertools import permutations
from math import gcd
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
NEG = "--negative-control" in sys.argv
NCHK = 0
N = 64


def check(cond, msg):
    global NCHK
    NCHK += 1
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)
    print("  ok ", msg)


def main() -> int:
    t0 = time.time()
    from cathedral_engine import histories as H

    C = H.a5_classes()
    orbs = H.q24_orbits()
    orb_of = {D: i for i, o in enumerate(orbs) for D in o}
    check(len(C) == 768 and len(orbs) == 96, "768 proper-A5 classes, 96 Q24 orbits (engine)")
    ORB1 = 5                                            # Q65's orbit 1 = engine Q24 orbit 5 (fibre-audit notation)
    O1 = frozenset(orbs[ORB1])

    # ------------------------------------------------------------------ N, its outer half, gamma (as in the lift-slot result)
    codes = H.a5_on_codes()
    A5set = set(codes)
    qcode = lambda tau, t: tuple(sum((((c >> a) & 1) ^ ((t >> tau[a]) & 1)) << tau[a] for a in range(6)) for c in range(N))
    axis_img = {tuple(next(b for b in range(6) if p[1 << a] ^ p[0] in (1 << b,)) for a in range(6)) for p in codes}
    comp = lambda x, y: tuple(x[y[i]] for i in range(len(y)))
    inv6 = lambda tau: tuple(sorted(range(6), key=lambda i: tau[i]))
    nrm_ax = [tau for tau in permutations(range(6)) if {comp(comp(tau, s), inv6(tau)) for s in axis_img} == axis_img]
    Nq = []
    for tau in nrm_ax:
        for t in range(64):
            q = qcode(tau, t)
            qi = [0] * N
            for c, x in enumerate(q):
                qi[x] = c
            if {tuple(q[p[qi[c]]] for c in range(N)) for p in codes} == A5set:
                Nq.append((tau, t, q))
    outer = [x for x in Nq if x[0] not in axis_img]
    check(len(Nq) == 240 and len(outer) == 120, "N: 240 signed axis permutations normalising A5 (120 outer)")
    Nset = {q for _, _, q in Nq}
    act = lambda tau, t, D: tuple(2 * tau[x // 2] + ((x & 1) ^ ((t >> tau[x // 2]) & 1)) for x in D)
    Icl = {D: H.class_of(tuple(x ^ 1 for x in D)) for D in C}
    tau_g, t_g, _ = outer[0]
    gam = {D: H.class_of(act(tau_g, t_g, D)) for D in C}
    if NEG:
        gam = dict(Icl)

    # ------------------------------------------------------------------ carriers, exact integers
    CP = H.carrier_projectors()
    den = 1
    for nm in ("P8", "H3", "H5"):
        for row in CP[nm]:
            for x in row:
                den = den * x.denominator // gcd(den, x.denominator)
    Pint = {nm: np.array([[int(x * den) for x in row] for row in CP[nm]], dtype=np.int64) for nm in ("P8", "H3", "H5")}
    check(den == 60 and np.array_equal(Pint["P8"], Pint["H3"] + Pint["H5"]), "P8 = H3 + H5 exactly (common denominator 60)")
    idx = {D: np.array(H.dictionary_index(D)) for D in C}
    pull = lambda nm, D: Pint[nm][np.ix_(idx[D], idx[D])]

    # ------------------------------------------------------------------ Part A: every lift is an involution after sigma_0
    print("Part A: s_beta = f_beta o sigma_0, f_beta(y) = y xor beta_{y>>1} an involution")
    s0 = np.array(H.sigma_lift(H.SIGMA0_BETA))
    inv0 = np.argsort(s0)
    check(all(int(s0[h]) >> 1 == h & 31 for h in range(N)), "sigma_0(h) >> 1 = h mod 32: the top five bits of the image are the lift-pair label i")
    tests = [0, (1 << 32) - 1, 0x55555555, 0x33333333, 0x0F0F0F0F, 0x00FF00FF, 0x0000FFFF, 0x9E3779B9] + [1 << i for i in range(32)]
    fb = lambda beta: np.array([y ^ ((beta >> (y >> 1)) & 1) for y in range(N)])
    check(all(np.array_equal(np.array(H.sigma_lift(b)), fb(b)[s0]) and np.array_equal(fb(b)[fb(b)], np.arange(N)) for b in tests)
          and all(H.sigma_lift(b)[h] == int(s0[h]) ^ ((b >> (h & 31)) & 1) for b in (0, (1 << 32) - 1) for h in range(N)),
          "every lift factors as s_beta = f_beta o sigma_0 with f_beta an involution (formula: s_beta(h) = sigma_0(h) xor "
          "beta_{h mod 32}, one bit per output; checked on 40 lifts incl. all one-bit lifts)")

    # ------------------------------------------------------------------ Part B: the sector form, and gamma as the sector swap
    print("Part B: pair-local sector overlaps of A = X_D with B = sigma_0.X_D; gamma acts as the sector swap")
    vp, vm = np.array([1, 1]), np.array([1, -1])           # unnormalised |+>, |-> on the new bit 0

    def sectors(A):
        A4 = A.reshape(32, 2, 32, 2)
        return {(u, v): np.einsum('f,ifjg,g->ij', vp if u == "+" else vm, A4, vp if v == "+" else vm) for u in "+-" for v in "+-"}

    def sec_prod(A):
        """pair-local sector overlaps (x4): pp, mm, pm, mp; row index = image pair i, column = image pair j."""
        a, b = sectors(A), sectors(A[np.ix_(inv0, inv0)])
        return {k: a[k] * b[k] for k in a}

    SP = {D: sec_prod(pull("H3", D)) for D in C}

    def overlap(A, beta):
        s = np.array(H.sigma_lift(beta))
        return int(np.trace(A[np.ix_(s, s)] @ A))

    def sector_eval(sp, beta):
        x = np.array([1 - 2 * ((beta >> i) & 1) for i in range(32)], dtype=np.int64)
        return int((sp["+", "+"] + x[:, None] * sp["-", "+"] + x[None, :] * sp["+", "-"] + np.outer(x, x) * sp["-", "-"]).sum())

    probe = [min(orbs[o]) for o in (ORB1, 57, 82, 10, 0, 40, 95)]
    check(all(sector_eval(SP[D], b) == 4 * overlap(pull("H3", D), b) for D in probe for b in tests),
          "4 O_D(x) = sum_ij [pp + x_i mp + x_j pm + x_i x_j mm]_ij exactly (unnormalised |+->; 7 classes incl. B, 40 lifts)")
    swap_ok = all(np.array_equal(SP[gam[D]]["+", "+"], SP[D]["-", "-"]) and np.array_equal(SP[gam[D]]["-", "-"], SP[D]["+", "+"])
                  and np.array_equal(SP[gam[D]]["+", "-"], SP[D]["-", "+"]) and np.array_equal(SP[gam[D]]["-", "+"], SP[D]["+", "-"])
                  for D in C)
    check(swap_ok, "gamma acts on every pair-local overlap as the sector swap pp <-> mm, pm <-> mp (all 768 classes; "
                   "K = (parity of the top five bits) x Z_0, and Z_0 exchanges |+> and |->)")
    check(all(np.array_equal(SP[D][k], SP[D][k].T) for D in C for k in (("+", "+"), ("-", "-")))
          and all(np.array_equal(SP[D]["+", "-"], SP[D]["-", "+"].T) for D in C),
          "symmetry of A, B: pp, mm symmetric, pm = mp^T (all 768 classes)")

    # ------------------------------------------------------------------ Part C: the identity decided
    print("Part C: THEOREM - O_D = O_gD on all 2^32 lifts  <=>  (Q) pp = mm off the diagonal and (L) row sums of mp - pm vanish")
    off = ~np.eye(32, dtype=bool)
    Rb = [np.array([[2 * i + (e ^ b) for e in (0, 1)] for i in range(32)]) for b in (0, 1)]
    Hs = np.array([[i + 32 * e for e in (0, 1)] for i in range(32)])
    sg = (1, -1)

    def Tblk(A):
        A2 = A[Hs[:, :, None, None], Hs[None, None, :, :]]
        return [[np.einsum('iejf,iejf->ij', A[Rb[b][:, :, None, None], Rb[bp][None, None, :, :]], A2) for bp in (0, 1)] for b in (0, 1)]

    def coeffs(A):
        """4 x multilinear expansion of Tr(P_s A P_s^T A) in x_i (exactly as s2.gate_a_outer_class_lift_slot)."""
        T = [[t.tolist() for t in row] for row in Tblk(A)]
        c0, lin, quad = 0, [0] * 32, [[0] * 32 for _ in range(32)]
        for i in range(32):
            g0, g1 = T[0][0][i][i], T[1][1][i][i]
            c0 += 2 * (g0 + g1)
            lin[i] += 2 * (g0 - g1)
            for j in range(32):
                if i == j:
                    continue
                f = [[T[b][bp][i][j] for bp in (0, 1)] for b in (0, 1)]
                c0 += sum(f[b][bp] for b in (0, 1) for bp in (0, 1))
                lin[i] += sum(sg[b] * f[b][bp] for b in (0, 1) for bp in (0, 1))
                lin[j] += sum(sg[bp] * f[b][bp] for b in (0, 1) for bp in (0, 1))
                quad[min(i, j)][max(i, j)] += sum(sg[b] * sg[bp] * f[b][bp] for b in (0, 1) for bp in (0, 1))
        return c0, np.array(lin, dtype=np.int64), np.array(quad, dtype=np.int64)

    cf = {(nm, D): coeffs(pull(nm, D)) for nm in ("H3", "P8", "H5") for D in C}
    dQ = {D: (SP[D]["+", "+"] - SP[D]["-", "-"]) * off for D in C}
    dL = {D: (SP[D]["-", "+"] - SP[D]["+", "-"]) * off for D in C}
    iu = np.triu_indices(32, 1)
    ok = True
    for D in C:
        a, b = cf[("H3", D)], cf[("H3", gam[D])]
        # sector prediction of the coefficients of 4(O_D - O_gD) (cf holds 4 x the coefficients): const, linear, quadratic
        c_pred = int(dQ[D].sum())
        l_pred = 2 * dL[D].sum(axis=1)
        q_pred = -2 * dQ[D]
        if not ((a[0] - b[0]) == c_pred and np.array_equal(a[1] - b[1], l_pred)
                and np.array_equal((a[2] - b[2])[iu], q_pred[iu])):
            ok = False
            break
    check(ok or NEG, "on all 768 classes the gamma-difference of the multilinear coefficients (constant, 32 linear, 496 "
                     "quadratic) equals the sector prediction: const = sum_{i!=j}(pp-mm), lin_i = 2 sum_j (mp-pm)_ij, "
                     "quad_ij = -2 (pp-mm)_ij")
    blind = frozenset(D for D in C if cf[("H3", D)][0] == cf[("H3", gam[D])][0]
                      and np.array_equal(cf[("H3", D)][1], cf[("H3", gam[D])][1]) and np.array_equal(cf[("H3", D)][2], cf[("H3", gam[D])][2]))
    QL = frozenset(D for D in C if not dQ[D].any() and not dL[D].sum(axis=1).any())
    check(blind == QL, "blind on all 2^32 lifts  <=>  (Q) and (L), as sets of classes (all 768)")
    # directed-cut (circulation) form
    circ = True
    for D in probe:
        T = Tblk(pull("H3", D))
        w = T[1][0] * off
        for bta in tests:
            Sb = np.array([(bta >> i) & 1 for i in range(32)], dtype=bool)
            cut = int(w[np.ix_(Sb, ~Sb)].sum())
            if 4 * cut != overlap(pull("H3", D), bta) - overlap(pull("H3", gam[D]), bta):
                circ = False
    check(circ or NEG, "directed-cut form: O_D - O_gD = 4 sum_{i in S, j not in S} w_ij, w_ij = T_ij(1,0), S = {i: beta_i = 1} "
                       "(7 classes, 40 lifts)")

    # ------------------------------------------------------------------ Part D: classification
    print("Part D: CLASSIFICATION of the 768 classes by the sector conditions")
    Qset = frozenset(D for D in C if not dQ[D].any())
    Lset = frozenset(D for D in C if not dL[D].sum(axis=1).any())
    Lpair = frozenset(D for D in C if not dL[D].any())
    cset = frozenset(D for D in C if int(dQ[D].sum()) == 0)
    print(f"     (Q) pp = mm off-diagonal: {len(Qset)} classes; (L) row sums of mp - pm vanish: {len(Lset)}; "
          f"mp = pm pairwise: {len(Lpair)}; constant term equal: {len(cset)}")
    check(Qset == O1, "(Q) alone holds EXACTLY on the 8 classes of orbit 1 (engine Q24 orbit 5)")
    check(O1 <= Lpair and blind == O1, "on orbit 1, (L) holds pair by pair (mp = pm off the diagonal): every pair-local overlap "
                                       "vector is gamma-fixed; the blind set is exactly orbit 1")
    w0 = frozenset(D for D in C if not (Tblk(pull("H3", D))[1][0] * off).any())
    check(w0 == O1, "w = T(1,0) vanishes off the diagonal exactly on orbit 1; no class carries a non-zero circulation")
    first = Counter("const" if D not in cset else "lin" if D not in Lset else "quad" if D not in Qset else "none" for D in C)
    check(first == Counter({"const": 400, "lin": 200, "quad": 160, "none": 8}),
          "first differing order from the sector data: constant 400, linear 200, quadratic only 160, never 8 "
          "(= s2.gate_a_outer_class_lift_slot, Part C)")
    check(all(SP[D][k][off].any() for D in O1 for k in SP[D]),
          "on orbit 1 none of the four sector products vanishes off the diagonal: the balance is a cancellation, not a zero")

    # ------------------------------------------------------------------ Part E: dead ends, exact
    print("Part E: the candidate mechanisms that fail")
    parh = np.array([(-1) ** bin(h).count("1") for h in range(N)], dtype=np.int64)
    Kh = np.outer(parh, parh)
    s0impl = frozenset(D for D in C if np.array_equal(pull("H3", D)[np.ix_(inv0, inv0)], pull("H3", D) * Kh))
    trans_in_N = 0
    for D in C:
        ix = idx[D]
        ixi = np.argsort(ix)
        q = tuple(int(ix[s0[ixi[c]]]) for c in range(N))
        trans_in_N += q in Nset
    check(len(s0impl) == 0 and trans_in_N == 0,
          "sigma_0 does NOT implement gamma: sigma_0.H3_D != K H3_D K on all 768 classes, and sigma_0 transports into N on none")
    X0 = np.array([h ^ 1 for h in range(N)])
    pairblk = np.array([[(x >> 1) == (y >> 1) for y in range(N)] for x in range(N)])

    def pair_sign(M, Nm):
        """a sign lambda constant on each lift pair with M = Lambda Nm Lambda, or None (exact propagation over pair blocks)."""
        if not np.array_equal(np.abs(M), np.abs(Nm)):
            return None
        lam = [0] * 32
        for s_ in range(32):
            if lam[s_]:
                continue
            lam[s_] = 1
            stck = [s_]
            while stck:
                i = stck.pop()
                for j in range(32):
                    bm, bn = M[2 * i:2 * i + 2, 2 * j:2 * j + 2], Nm[2 * i:2 * i + 2, 2 * j:2 * j + 2]
                    nz = bn != 0
                    if not nz.any():
                        continue
                    r = set((bm[nz] // bn[nz]).tolist())
                    if len(r) != 1:
                        return None
                    want = lam[i] * r.pop()
                    if lam[j] == 0:
                        lam[j] = want
                        stck.append(j)
                    elif lam[j] != want:
                        return None
        return tuple(lam)

    zt = sum(pair_sign(pull("H3", D) * Kh, pull("H3", D)) is not None for D in C)
    xzt = sum(pair_sign(pull("H3", D) * Kh, pull("H3", D)[np.ix_(X0, X0)]) is not None for D in C)
    check(zt == 0 and xzt == 0,
          "no pair-local signed symmetry realises gamma: K H3_D K != Lambda H3_D Lambda and != Lambda X_0 H3_D X_0 Lambda for every "
          "sign Lambda constant on lift pairs, on all 768 classes (either would commute with every f_beta and force blindness)")
    ent = frozenset(D for D in C if not ((pull("H3", D)[X0, :] * pull("H3", D)[np.ix_(inv0, inv0)]) * ~pairblk).any())
    check(len(ent) == 0, "no entrywise support disjointness: (X_0 A) o B is non-zero off the pair blocks on every class")
    Wal = np.array([[(-1) ** bin(S & c).count("1") for c in range(N)] for S in range(N)], dtype=np.int64)
    rot = lambda S: ((S << 1) | (S >> 5)) & 63
    supp = {}
    for D in C:
        Ah = Wal @ pull("H3", D) @ Wal.T
        supp[D] = frozenset(int(S) for S in np.nonzero(np.diag(Ah))[0])
    check(all(len(s) == 10 and all(bin(S).count("1") == 3 and (S ^ 63) not in s for S in s) for s in supp.values()),
          "the Walsh support of H3_D (history coordinates) is 10 weight-3 characters, one from each complementary pair")
    check(NEG or all(supp[gam[D]] == frozenset(S ^ 63 for S in supp[D]) for D in C),
          "gamma replaces the support by its complement (K = chi_{111111})")
    swapset = frozenset(D for D in C if frozenset(rot(S) for S in supp[D]) == frozenset(S ^ 63 for S in supp[D]))
    S = H.twirled_chronologies()
    fbk = {}
    for D in C:
        fbk.setdefault(S[D].tobytes(), []).append(D)
    fib_of = {D: frozenset(f) for f in fbk.values() for D in f}
    selfp = frozenset(D for o in orbs if all(fib_of[x] <= frozenset(o) for x in o) for D in o)
    sw_orbs = sorted({orb_of[D] for D in swapset})
    print(f"     sigma_0 maps the support onto the gamma-support on {len(swapset)} classes, Q24 orbits {sw_orbs}; "
          f"self-paired among them: {sorted({orb_of[D] for D in swapset & selfp})}")
    check(len(set(supp.values())) == 12 and len({supp[D] for D in swapset}) == 2,
          "H3_D takes only 12 distinct Walsh supports over the 768 classes; the support-swap classes use 2 of them")
    check(len(swapset) == 128 and len(sw_orbs) == 16 and all(set(orbs[o]) <= swapset for o in sw_orbs)
          and all(fib_of[D] <= swapset for D in swapset) and sorted({orb_of[D] for D in swapset & selfp}) == [5, 14, 54, 61]
          and O1 <= swapset and len(swapset - O1) == 120,
          "sigma_0 maps the Walsh support onto the gamma-support exactly on 128 classes: 16 whole Q24 orbits, a union of "
          "S_D-fibres, 4 of them self-paired (engine 5 = orbit 1, 14, 54, 61).  Necessary for blindness on this space, "
          "not sufficient (120 of them are not blind)")

    # ------------------------------------------------------------------ Part F: P8 and the cross term
    print("Part F: X = P8; the H3-H5 cross term")
    eqc = lambda a, b: a[0] == b[0] and np.array_equal(a[1], b[1]) and np.array_equal(a[2], b[2])
    cross = {D: (cf[("P8", D)][0] - cf[("H3", D)][0] - cf[("H5", D)][0], cf[("P8", D)][1] - cf[("H3", D)][1] - cf[("H5", D)][1],
                 cf[("P8", D)][2] - cf[("H3", D)][2] - cf[("H5", D)][2]) for D in C}
    h5blind = all(eqc(cf[("H5", D)], cf[("H5", gam[D])]) for D in C)
    crossblind = frozenset(D for D in C if eqc(cross[D], cross[gam[D]]))
    p8blind = frozenset(D for D in C if eqc(cf[("P8", D)], cf[("P8", gam[D])]))
    print(f"     cross term gamma-blind on every lift on {len(crossblind)} classes; P8 on {len(p8blind)}")
    check(h5blind and crossblind == O1 and p8blind == O1,
          "H5 is blind on every class; the H3-H5 cross term is blind on every lift exactly on orbit 1; so P8 is blind exactly on orbit 1")

    print(f"\ns2.gate_a_orbit1_sector_balance: all {NCHK} checks passed in {time.time() - t0:.1f} s")
    print("THEOREM: every lift is an involutive controlled flip after sigma_0, and gamma acts on each pair-local overlap of the")
    print("  carrier with its sigma_0-transport as the bit-0 sector swap.  So O_D = O_gD on all 2^32 lifts iff (Q) pp = mm off")
    print("  the diagonal and (L) the rows of mp - pm sum to zero.  (Q) holds exactly on Q65's orbit 1, where (L) holds pair")
    print("  by pair: orbit 1's total blindness IS pair-local sector balance.  sigma_0 does not implement gamma (dead end).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
