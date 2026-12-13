#!/usr/bin/env python3
"""s2.gate_a_lift_covariance_all_lifts -- certificate (P2.2, the coupled D-sigma block).  Exits non-zero on failure.

Question.  `s2.gate_a_ft2_not_rho2_symmetry` (Parts E, F) tested "the twirled chronology S_D is symmetric under a
lift, or under the square of a lift" only for the two uniform lifts sigma_0, sigma_1 and X's 16 tied maximising
lifts.  Here the same question is decided for ALL 2^32 URT lifts on ALL 768 classes, by a structural reduction that
replaces the case analysis:

Part A  LEMMA (successor permutations).  A permutation g of the 64 histories with g(h) in succ(h) = {2h, 2h+1}
        (mod 64) for every h is exactly a lift sigma_beta (2^32, beta -> sigma_beta injective).  The square of a lift
        is a 2-step successor permutation (g(h) in 4h + {0,1,2,3}); on the block h = y (mod 16) it depends only on
        beta_y, beta_{y+16}, beta_{2y}, beta_{2y+1}.  Among the 46,080 signed digit permutations exactly 2 are
        1-step successor maps (sigma_0, sigma_1) and exactly 8 are 2-step successor maps; exactly 2 of those 8 are
        squares of lifts (sigma_0^2, sigma_1^2), each the square of exactly one lift.
Part B  CLASSIFICATION (all 768 classes, exhaustive search over the successor permutations, every hit re-verified
        on the full 64 x 64 matrix).
        B1  No lift at all (of the 2^32) is a symmetry of any S_D.
        B2  The 2-step successor permutations that are symmetries of S_D, class by class.
        B3  Lambda(D) = {beta : sigma_beta^2 is a symmetry of S_D}: computed for every class.
        B4  The joint premise "S_D is symmetric under the square of one of D's own maximising lifts (the lift every
            Q64/Q65 premise uses)", decided on all 768 classes.
Part C  URT-edge profile (s2 RESUME item 1) on B: for each base class and each element g of the symmetry group
        G_D x <I> of S_D, the number of URT edges that g maps to URT edges.

Exact throughout: integer S_D from the engine, integer combinatorics.  No measured value, no fitted number;
delta_star and delta_cl do not enter.
"""
from __future__ import annotations

import contextlib
import io
import os
import runpy
import sys
import time
from collections import Counter
from itertools import permutations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
Q65 = "research_archive/2026-11-13_q65_horizon_conditioned_selection/Q65_HORIZON_SELECTION_CERTIFICATE.py"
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


# ---------------------------------------------------------------------------------------------- successor structure
def succ_set(h: int, k: int) -> frozenset:
    """the k-step URT successors of h: 2^k h + r (mod 64), r < 2^k"""
    return frozenset(((h << k) % N) + r for r in range(1 << k))


def blocks_of(k: int):
    """h and h' share their k-step successor set iff h = h' (mod 2^(6-k)); each block maps onto 2^k targets"""
    m = 1 << (6 - k)
    return [([y + m * t for t in range(1 << k)], sorted(succ_set(y, k))) for y in range(m)]


def lift(beta: int) -> tuple:
    """engine convention (cathedral_engine.histories.sigma_lift): sigma(h) = 2h mod 64 + (h_5 xor beta_{h mod 32})"""
    return tuple(((2 * h) % N) | (((h >> 5) & 1) ^ ((beta >> (h & 31)) & 1)) for h in range(N))


def square_on_block(y: int, bits: dict) -> tuple:
    """sigma_beta^2 on the 2-step block {y, y+16, y+32, y+48}, from the beta bits it reads"""
    out = []
    for t in range(4):
        h = y + 16 * t
        s1 = ((2 * h) % N) | (((h >> 5) & 1) ^ bits[h & 31])
        out.append(((2 * s1) % N) | (((s1 >> 5) & 1) ^ bits[s1 & 31]))
    return tuple(out)


def block_vars(y: int) -> tuple:
    return tuple(sorted({y, y + 16, 2 * y, 2 * y + 1}))


def solve_square(g) -> list:
    """all beta with sigma_beta^2 = g (g a 2-step successor permutation), by consistent block assignments"""
    per = []
    for y in range(16):
        vs = block_vars(y)
        tgt = tuple(g[y + 16 * t] for t in range(4))
        per.append([dict(zip(vs, bb)) for bb in product((0, 1), repeat=len(vs))
                    if square_on_block(y, dict(zip(vs, bb))) == tgt])
    sols = []

    def rec(y, asg):
        if y == 16:
            check_all = len(asg) == 32
            if check_all:
                sols.append(sum(b << x for x, b in asg.items()))
            return
        for d in per[y]:
            if all(asg.get(x, b) == b for x, b in d.items()):
                rec(y + 1, {**asg, **d})

    rec(0, {})
    return sols


def successor_symmetries(S, k: int) -> list:
    """every permutation g with g(h) in succ_set(h, k) for all h and S[g h, g h'] = S[h, h'] for all h, h'.
    Exhaustive: per block all bijections onto its targets, pruned only by necessary conditions (row/column
    multisets, the diagonal, within-block entries), then backtracking with the cross-block entries."""
    Sl = S.tolist()
    sig = [(tuple(sorted(Sl[h])), tuple(sorted(S[:, h].tolist())), Sl[h][h]) for h in range(N)]
    blks = blocks_of(k)
    opts = []
    for src, tg in blks:
        good = []
        for p in permutations(tg):
            if any(sig[src[i]] != sig[p[i]] for i in range(len(src))):
                continue
            if any(Sl[p[i]][p[j]] != Sl[src[i]][src[j]] for i in range(len(src)) for j in range(len(src))):
                continue
            good.append(p)
        opts.append(good)
    g = [None] * N
    done = []
    sols = []

    def rec(b):
        if b == len(blks):
            sols.append(tuple(g))
            return
        src = blks[b][0]
        for p in opts[b]:
            ok = True
            for i, h in enumerate(src):
                gh = p[i]
                rh, rgh = Sl[h], Sl[gh]
                for x in done:
                    if rgh[g[x]] != rh[x] or Sl[g[x]][gh] != Sl[x][h]:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                for i, h in enumerate(src):
                    g[h] = p[i]
                done.extend(src)
                rec(b + 1)
                del done[-len(src):]
                for h in src:
                    g[h] = None

    rec(0)
    return sols


def signed_digit(pi, s) -> tuple:
    """the history permutation with bit pi(i) of g(h) equal to h_i xor s_{pi(i)}"""
    out = []
    for h in range(N):
        v = 0
        for i in range(6):
            v |= (((h >> i) & 1) << pi[i])
        out.append(v ^ s)
    return tuple(out)


def as_signed_digit(g):
    """(pi, s) if g is a signed digit permutation, else None"""
    s = g[0]
    pi = []
    for i in range(6):
        d = g[1 << i] ^ s
        if bin(d).count("1") != 1:
            return None
        pi.append(d.bit_length() - 1)
    pi = tuple(pi)
    return (pi, s) if signed_digit(pi, s) == tuple(g) else None


def main() -> int:
    t0 = time.time()
    import numpy as np
    from cathedral_engine import histories as H

    C = H.a5_classes()
    S = H.twirled_chronologies()
    orbs = H.q24_orbits()
    orb_of = {D: i for i, o in enumerate(orbs) for D in o}
    check(len(C) == 768 and len(orbs) == 96, "768 proper-A5 classes, 96 Q24 orbits (engine)")
    check(all(lift(b) == H.sigma_lift(b) for b in (H.SIGMA0_BETA, H.SIGMA1_BETA, 0x5A5A5A5A, 0x0F0F1234)),
          "the lift convention here is the engine's sigma_lift")
    sym = lambda D, g: bool(np.array_equal(S[D][np.ix_(list(g), list(g))], S[D]))

    # ------------------------------------------------------------------ Part A: successor permutations
    print("Part A: lifts are the 1-step successor permutations; their squares are 2-step successor permutations")
    b1 = blocks_of(1)
    check(len(b1) == 32 and all(src == [x, x + 32] and tg == [(2 * x) % N, (2 * x) % N + 1] for x, (src, tg) in enumerate(b1)),
          "1-step blocks: {x, x+32} -> {2x, 2x+1} (mod 64), 32 blocks of 2, so 2^32 successor permutations")
    check(all(lift(b)[x] & 1 == (b >> x) & 1 and lift(b)[x + 32] == lift(b)[x] ^ 1
              for b in (0, (1 << 32) - 1, 0x12345678, 0x9ABCDEF0) for x in range(32)),
          "sigma_beta(x) = 2x + beta_x and sigma_beta(x+32) = 2x + (1 - beta_x): beta -> sigma_beta is injective onto them")
    b2 = blocks_of(2)
    check(len(b2) == 16 and all(len(src) == 4 and tg == [(4 * y) % N + r for r in range(4)] for y, (src, tg) in enumerate(b2)),
          "2-step blocks: {y, y+16, y+32, y+48} -> {4y, .., 4y+3}, 16 blocks of 4 (24^16 successor permutations)")
    sq = lambda s: tuple(s[s[h]] for h in range(N))
    for beta in (0, (1 << 32) - 1, 0x13572468, 0xDEADBEEF, 0x0000FFFF):
        s2 = sq(lift(beta))
        check(all(s2[h] in succ_set(h, 2) for h in range(N)) and
              all(square_on_block(y, {x: (beta >> x) & 1 for x in block_vars(y)}) == tuple(s2[y + 16 * t] for t in range(4))
                  for y in range(16)),
              f"beta = {beta:#010x}: sigma^2 is a 2-step successor permutation, read blockwise from beta_y, beta_y+16, beta_2y, beta_2y+1")
    nloc = Counter(len({square_on_block(y, dict(zip(block_vars(y), bb))) for bb in product((0, 1), repeat=len(block_vars(y)))})
                   for y in range(16))
    check(nloc == Counter({16: 14, 8: 2}),
          "per block the lift-square bijections number 16 of 24 (14 blocks); 8 on y = 0 and y = 15, where a beta bit repeats")

    B6 = [(pi, s) for pi in permutations(range(6)) for s in range(64)]
    check(len(B6) == 46080, "46,080 signed digit permutations")
    one = [(pi, s) for pi, s in B6 if all(signed_digit(pi, s)[h] in succ_set(h, 1) for h in range(N))]
    check(sorted(signed_digit(pi, s) for pi, s in one) == sorted([lift(H.SIGMA0_BETA), lift(H.SIGMA1_BETA)]),
          "exactly 2 signed digit permutations are 1-step successor maps: sigma_0 and sigma_1 (Q62 C2)")
    two = [(pi, s) for pi, s in B6 if all(signed_digit(pi, s)[h] in succ_set(h, 2) for h in range(N))]
    rho2 = (2, 3, 4, 5, 0, 1)
    twist = (2, 3, 4, 5, 1, 0)
    check(len(two) == 8 and {pi for pi, _ in two} == {rho2, twist} and {s for _, s in two} == {0, 1, 2, 3},
          "exactly 8 signed digit permutations are 2-step successor maps: rho^2 and the twisted (h4 -> 1, h5 -> 0), signs on bits 0, 1")
    sq_of = {(pi, s): solve_square(signed_digit(pi, s)) for pi, s in two}
    check({k: v for k, v in sq_of.items() if v} == {(rho2, 0): [H.SIGMA0_BETA], (rho2, 3): [H.SIGMA1_BETA]},
          "of the 8, exactly sigma_0^2 = (rho^2, 0) and sigma_1^2 = (rho^2, signs 0,1) are lift squares, each of exactly one lift")
    check(solve_square(sq(lift(0x13572468))) == [0x13572468] and solve_square(sq(lift(0xDEADBEEF))) == [0xDEADBEEF],
          "the square solver recovers a generic lift uniquely from its square (spot checks)")

    # ------------------------------------------------------------------ the record base, executed
    cwd = os.getcwd()
    os.chdir(ROOT)
    t1 = time.time()
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            g65 = runpy.run_path(str(ROOT / Q65))
    except SystemExit as e:
        check(e.code in (0, None), f"archived Q65 certificate exited {e.code}")
    finally:
        os.chdir(cwd)
    print(f"     archived Q65 certificate executed unmodified ({time.time() - t1:.1f} s)")
    O = {"1": frozenset(g65["O1"]), "3": frozenset(g65["O3"]), "5": frozenset(g65["O5"]), "X": frozenset(g65["X"])}
    check(all(len(v) == 8 and v <= set(C) for v in O.values()), "Q65 base B: four orbits of 8 engine classes")
    rot = lambda D, k: tuple(D[(j + k) % 6] for j in range(6))
    rho2fixed = frozenset(D for D in C if H.class_of(rot(D, 2)) == D)
    check(len(rho2fixed) == 24 and not (rho2fixed & (O["1"] | O["3"] | O["5"] | O["X"])),
          "the 24 rho^2-fixed classes (s2.gate_a_ft2_not_rho2_symmetry Part A), disjoint from B")

    # ------------------------------------------------------------------ Part B: all 768 classes, all 2^32 lifts
    print("Part B: successor-permutation symmetries of S_D on all 768 classes (exhaustive)")
    t2 = time.time()
    A1 = {D: successor_symmetries(S[D], 1) for D in C}
    check(all(all(sym(D, g) for g in A1[D]) for D in C), "every 1-step hit re-verified on the full matrix")
    check(all(not A1[D] for D in C),
          "B1: no lift sigma_beta, of all 2^32, is a symmetry of any S_D (768 classes)")
    A2 = {D: successor_symmetries(S[D], 2) for D in C}
    check(all(all(sym(D, g) and all(g[h] in succ_set(h, 2) for h in range(N)) for g in A2[D]) for D in C),
          "every 2-step hit re-verified: a 2-step successor permutation and S_D[g h, g k] = S_D[h, k] on all 4096 entries")
    print(f"     exhaustive searches done in {time.time() - t2:.1f} s")
    cnt = Counter(len(A2[D]) for D in C)
    print("     number of 2-step successor symmetries per class:", dict(sorted(cnt.items())))
    allsd = all(as_signed_digit(g) is not None for D in C for g in A2[D])
    check(allsd, "B2: every 2-step successor symmetry of every S_D is a signed digit permutation")
    kinds = Counter(as_signed_digit(g) for D in C for g in A2[D])
    print("     their (digit map, sign mask) types and class counts:", {f"{'rho2' if k[0] == rho2 else 'twist'},s={k[1]}": v for k, v in kinds.items()})
    check(set(kinds) <= set(two), "B2: they lie among the 8 signed 2-step successor maps of Part A")
    lam = {D: sorted({b for g in A2[D] for b in solve_square(g)}) for D in C}
    if NEG:   # smuggle sigma_1 into Lambda on orbit X: the classification check below must fail
        for D in O["X"]:
            lam[D] = sorted(set(lam[D]) | {H.SIGMA1_BETA})
    with0 = frozenset(D for D in C if lam[D] == [H.SIGMA0_BETA])
    with1 = frozenset(D for D in C if lam[D] == [H.SIGMA1_BETA])
    check(all(lam[D] in ([], [H.SIGMA0_BETA], [H.SIGMA1_BETA]) for D in C),
          "B3: on every class Lambda(D) = {beta : sigma_beta^2 symmetric} is empty, {sigma_0} or {sigma_1}")
    check(with1 == O["1"] | O["3"] | O["5"],
          "B3: Lambda(D) = {sigma_1} exactly on the 24 classes of record orbits 1, 3, 5")
    check(with0 == rho2fixed, "B3: Lambda(D) = {sigma_0} exactly on the 24 rho^2-fixed classes (three Q24 orbits)")
    check(all(not lam[D] for D in O["X"]), "B3: on orbit X no lift of the 2^32 has its square as a symmetry of S_D")
    nonempty_orbs = sorted({orb_of[D] for D in with0 | with1})
    check(len(nonempty_orbs) == 6 and all(orbs[i] <= (with0 | with1) for i in nonempty_orbs),
          "B3: lift covariance (some lift's square is a symmetry) holds on exactly 48 classes = 6 whole Q24 orbits")
    for D in C:
        for g in A2[D]:
            if not solve_square(g):
                pi, s = as_signed_digit(g)
                assert (pi, s) in two
    nonsq = Counter(as_signed_digit(g) for D in C for g in A2[D] if not solve_square(g))
    print("     2-step successor symmetries that are no lift square:", {f"{'rho2' if k[0] == rho2 else 'twist'},s={k[1]}": v for k, v in nonsq.items()})

    # B4: the record's own lift
    def raw(Sm, x, b):
        base = (2 * x) % 64
        return int(Sm[x, base | b]) * int(Sm[x + 32, base | (1 ^ b)])

    def is_max_lift(D, beta):
        Sm = S[D]
        return all(raw(Sm, x, (beta >> x) & 1) >= raw(Sm, x, 1 - ((beta >> x) & 1)) for x in range(32))

    def max_lifts(D):
        Sm = S[D]
        beta0, tied = 0, []
        for x in range(32):
            v0, v1 = raw(Sm, x, 0), raw(Sm, x, 1)
            beta0 |= (v1 > v0) << x
            if v0 == v1:
                tied.append(x)
        return beta0, tied

    own = frozenset(D for D in C if any(is_max_lift(D, b) for b in lam[D]))
    B135 = O["1"] | O["3"] | O["5"]
    extra = own - B135
    extra_orbs = sorted({orb_of[D] for D in extra})
    rf_orbs = sorted({orb_of[D] for D in rho2fixed})
    check(B135 <= own and not (own & O["X"]), "B4: the joint premise holds on record orbits 1, 3, 5 (lift sigma_1) and fails on X")
    check(len(own) == 40 and extra <= rho2fixed and len(extra_orbs) == 2 and all(orbs[i] <= extra for i in extra_orbs),
          "B4: it ALSO holds on exactly two of the three rho^2-fixed Q24 orbits (16 classes): 40 classes = 5 Q24 orbits in all")
    check(all(max_lifts(D) == (H.SIGMA0_BETA, []) for D in extra),
          "B4: on those two orbits the maximising lift is unique and equals sigma_0, and sigma_0^2 is a symmetry of S_D")
    third = [i for i in rf_orbs if i not in extra_orbs]
    check(len(third) == 1 and all(not max_lifts(D)[1] and max_lifts(D)[0] not in (H.SIGMA0_BETA, H.SIGMA1_BETA)
                                  for D in orbs[third[0]]),
          "B4: on the third rho^2-fixed orbit the maximising lift is unique and is neither sigma_0 nor sigma_1")
    check(all(max_lifts(D) == (H.SIGMA1_BETA, []) for D in B135), "B4: on orbits 1, 3, 5 the maximising lift is unique and equals sigma_1")
    base_idx = {b: orb_of[min(O[b])] for b in "135X"}
    print(f"     engine Q24 orbit indices: record base {base_idx}; rho^2-fixed {rf_orbs}; "
          f"joint premise with sigma_0 on {extra_orbs}, sigma_0 not maximising on {third}")
    RES["extra_orbs"], RES["third"], RES["base_idx"] = extra_orbs, third, base_idx

    # ------------------------------------------------------------------ Part C: URT-edge profile on B
    print("Part C: URT-edge profile of the symmetry group G_D x <I> on the base classes (RESUME item 1)")
    Ihist = tuple(h ^ 63 for h in range(N))

    def gd_hist(D):
        idx = H.dictionary_index(D)
        inv = [0] * N
        for h, c in enumerate(idx):
            inv[c] = h
        return [tuple(inv[p[idx[h]]] for h in range(N)) for p in H.a5_on_codes()]

    def nurt(g):
        return sum(1 for h in range(N) for b in (0, 1) if g[(2 * h + b) % N] in succ_set(g[h], 1))

    s1sq = sq(lift(H.SIGMA1_BETA))
    prof = {}
    for b in "135X":
        rows = set()
        for D in sorted(O[b]):
            G = gd_hist(D)
            check(len(set(G)) == 60 and all(sym(D, g) for g in G) and sym(D, Ihist) and Ihist not in G,
                  f"orbit {b}, class {D}: G_D (60) and the complement I are symmetries of S_D, I not in G_D") if D == min(O[b]) else None
            GI = G + [tuple(Ihist[x] for x in g) for g in G]
            ident = tuple(range(N))
            vals = sorted(((nurt(g), as_signed_digit(g)) for g in GI if g not in (ident, Ihist)), key=lambda t: -t[0])
            top = vals[0][0]
            tops = sorted({v[1] for v in vals if v[0] == top})
            second = max(v[0] for v in vals if v[0] < top)
            rows.add((nurt(ident), nurt(Ihist), top, tuple(tops), second, s1sq in GI))
        prof[b] = rows
        print(f"     orbit {b}: (N(id), N(I), top N, top elements (pi, s), next N, sigma_1^2 in G_D x <I>) = {sorted(rows)}")
    check(all(len(prof[b]) == 1 for b in prof), "the URT-edge profile is constant on each base orbit")
    pB = {b: next(iter(prof[b])) for b in prof}
    check(all(pB[b][0] == 128 and pB[b][1] == 128 for b in pB), "N(identity) = N(I) = 128: the complement maps every URT edge to a URT edge")
    check(all(pB[b][5] for b in "135") and not pB["X"][5], "sigma_1^2 lies in G_D x <I> on orbits 1, 3, 5 and not on X")
    rho4 = (4, 5, 0, 1, 2, 3)
    s1m2 = tuple(sorted(range(N), key=lambda h: s1sq[h]))          # inverse permutation of sigma_1^2
    check(as_signed_digit(s1sq) == (rho2, 3) and as_signed_digit(s1m2) == (rho4, 48),
          "sigma_1^2 = (rho^2, signs on bits 0,1) and sigma_1^-2 = (rho^4, signs on bits 4,5) as signed digit maps")
    four = ((rho2, 3), (rho2, 60), (rho4, 15), (rho4, 48))
    check(all(pB[b][2] == 64 and pB[b][3] == tuple(sorted(four)) for b in "135"),
          "orbits 1, 3, 5: the top non-trivial count is 64 of 128, attained by exactly sigma_1^2, sigma_1^-2 and their complements")
    check(pB["1"][4] == 8 and pB["3"][4] == 32 and pB["5"][4] == 32, "the next counts: 8 on orbit 1, 32 on orbits 3 and 5")
    check(pB["X"][2] == 32 and pB["X"][3] == (((0, 3, 4, 1, 2, 5), 30), ((0, 3, 4, 1, 2, 5), 33)) and pB["X"][4] == 16,
          "orbit X: the top non-trivial count is 32, attained by one complement pair with digit map (1 3)(2 4), not a rotation; next 16")
    g1 = graph = {(h, lift(H.SIGMA1_BETA)[h]) for h in range(N)}
    g0 = {(h, lift(H.SIGMA0_BETA)[h]) for h in range(N)}
    check({(s1sq[a], s1sq[b]) for a, b in g1} == g1 and not any(s1sq[b] in succ_set(s1sq[a], 1) for a, b in g0),
          "structural: sigma_1^2 maps the graph of sigma_1 onto itself and every edge of sigma_0's graph off the URT edges (so 64)")
    for b in "135X":
        print(f"     orbit {b}: top non-trivial URT-edge count {pB[b][2]}, attained by {pB[b][3]}; next {pB[b][4]}")

    # ------------------------------------------------------------------ Part D: frame totals of the lift-covariant orbits
    print("Part D: the pulled-back frame total of each lift-covariant orbit (FT = rho fixes it, T_D = T0)")
    from itertools import combinations
    from cathedral_engine import geometry
    from cathedral_engine.fields import PHI
    P = geometry.vertices("icosahedron")
    AP = geometry.antipodal_pairs()
    zero = 0 * PHI
    dot = lambda u, v: sum((a * b for a, b in zip(u, v)), zero)
    bis = {}
    for a, b in combinations(range(6), 2):
        u = AP[a][0]
        nb = [v for v in AP[b] if dot(P[u], P[v]) == PHI]
        bis[frozenset((a, b))] = tuple(x + y for x, y in zip(P[u], P[nb[0]]))
    frames = []
    for p in bis:
        f = frozenset([p] + [q for q in bis if q != p and dot(bis[p], bis[q]) == zero])
        if f not in frames:
            frames.append(f)
    check(len(frames) == 5, "the 15 bisectors of axis pairs form 5 orthogonal frames (as in s2.gate_a_moduli_space)")
    act = lambda p, T: frozenset(frozenset(frozenset(p[x] for x in d) for d in s) for s in T)

    def pulled(D):
        inv = {D[j] // 2: j for j in range(6)}
        return frozenset(frozenset(frozenset(inv[x] for x in p) for p in f) for f in frames)

    rho = lambda k: tuple((j + k) % 6 for j in range(6))
    FT = lambda D: act(rho(1), pulled(D)) == pulled(D)
    FT2 = lambda D: act(rho(2), pulled(D)) == pulled(D)
    cov_orbs = sorted({orb_of[D] for D in with0 | with1})
    ftab = {i: (all(FT(D) for D in orbs[i]), all(FT2(D) for D in orbs[i])) for i in cov_orbs}
    print("     engine orbit: (FT on all its classes, FT2 on all its classes):", ftab)
    check(all(v[1] for v in ftab.values()), "every lift-covariant orbit lies in FT2")
    ft_joint = sorted(i for i in RES["extra_orbs"] + [base_idx[b] for b in "135"] if ftab[i][0])
    RES["ftab"], RES["ft_joint"] = ftab, ft_joint
    print("     FT and the joint premise (own maximising lift's square a symmetry) together hold on engine orbits", ft_joint)
    s0ft = [i for i in RES["extra_orbs"] if ftab[i][0]]
    check(len(s0ft) == 1 and ft_joint == sorted([base_idx["1"]] + s0ft) and not ftab[base_idx["3"]][0]
          and not ftab[base_idx["5"]][0],
          "FT + the joint premise leaves exactly two Q24 orbits with two different lifts: record orbit 1 (sigma_1) and one "
          "rho^2-fixed orbit on T0 (sigma_0); orbits 3, 5 are not on T0")
    lik = {i: H.conditioned_likelihood(S[min(orbs[i])])[0] for i in ft_joint}
    check(lik[base_idx["1"]] > lik[s0ft[0]], "the Q64 likelihood separates them (orbit 1 is its strict maximiser, Q65 executed above)")
    print("     minimal classes: rho^2-fixed orbits", {i: min(orbs[i]) for i in rf_orbs}, "; record base", {b: min(O[b]) for b in "135X"})

    print(f"\ns2.gate_a_lift_covariance_all_lifts: all {NCHK} checks passed in {time.time() - t0:.1f} s")
    print("LEMMA: lifts = 1-step successor permutations; lift squares = 2-step; among signed digit maps only sigma_0^2, sigma_1^2.")
    print("CLASSIFICATION: no lift of the 2^32 is a symmetry of any S_D; sigma_beta^2 is a symmetry exactly for beta = sigma_1")
    print("  on record orbits 1, 3, 5 and beta = sigma_0 on the 24 rho^2-fixed classes; X: none.  With D's own maximising")
    print("  lift the joint premise holds on 5 Q24 orbits: 1, 3, 5 (sigma_1) and two rho^2-fixed orbits (sigma_0).")
    return 0


RES = {}

if __name__ == "__main__":
    sys.exit(main())
