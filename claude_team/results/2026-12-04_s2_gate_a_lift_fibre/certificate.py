#!/usr/bin/env python3
"""Certificate for s2.gate_a_lift_fibre (P2.2). Exits non-zero on failure and prints what it proved.

P2.2 asks for the moduli space M of Gate A choices. The c-fibre result (s2.gate_a_c_fibre) certified the base
B = {orbit 1, orbit 3, orbit 5, orbit X} and the coefficient fibre C_b. This certificate classifies the lift
fibre Sigma_b over every branch b under every lift principle in the record, and under all 31 conjunctions of them.

A lift is sigma_beta, beta in {0,1}^32: bit x sends history x to 2x + beta_x and history x+32 to 2x + 1 - beta_x
(Q61's convention). Each bit decides one block: the 2 x 2 block of the twirled chronology S_D on rows
{x, x+32} and columns {2x, 2x+1}, with entries a = S[x,2x], b = S[x,2x+1], c = S[x+32,2x], d = S[x+32,2x+1].

The five archived lift principles:
  Lik  the likelihood family. Q64 conditioned likelihood; Q64 raw likelihood; Q65 n-step L_n for every n and
       the Doob limit (Q65 Theorem 1: the sigma-dependence is raw); Q65 uniform-marginal bridge; Q65 one-step
       Bayes conditional mode; and the posterior mode P(sigma | D, admissible and bijective) of Q65's
       "admissibility as data" reading, the reading that selects orbit 5. Per block: bit 0 iff ad > bc, tie iff ad = bc.
  Lin  Q64's unconditioned linear Q3 overlap Tr(S_D X_sigma^T) (recorded by Q64 as a dead end). Per block:
       bit 0 iff a + d > b + c.
  C3   Q61: the unique lift commuting with a C3 of rho_D(A5); exists only on the 48 exceptional classes.
  Fix  Q61: the 64 lifts fixed by the induced I, R, S actions (an F2-subspace of dimension 6).
  U    Q62 C3 / Q64 corroboration: lifts preserving the 40-word support of im U_h in dictionary coordinates.

Part A  Executes the archived Q65 certificate unmodified (it re-executes Q64, which re-executes Q61). The four
        branches and every archived object come from those runs.
Part B  The per-block reduction, exact. Each principle is a product of per-block conditions (Lik, Lin, U) or a
        finite set (C3, Fix). Lik's members are checked against Q64's own optimiser (raw and cond); the bridge and
        the admissibility-as-data posterior are reduced to ad vs bc exactly.
Part C  CLASSIFICATION. For each branch and each of the 31 non-empty conjunctions of {Lik, Lin, C3, Fix, U}, the
        exact set of lifts (size and members), on all 8 classes of the branch, plus <I,R,S> covariance.
Part D  The tie theorem. Over all 768 classes, a Lik tie at block x happens iff the block has rank 1 (ad = bc).
        On orbit X the four tied blocks have identical rows or identical columns, so every symmetric per-block
        functional ties there. Cycle types of the 16 tied lifts on X.
Part E  Constrained composites F|C = argmax over C of F. Lik|U is Q73 Part 4's carrier-pinched bridge, archived but
        only used there to pick the dictionary. Lik|Fix and Lin|Fix ("symmetry first, then likelihood") are not in
        the record. Exact margins.
"""
import contextlib
import io
import os
import runpy
import sys
import time
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
Q65 = "research_archive/2026-11-13_q65_horizon_conditioned_selection/Q65_HORIZON_SELECTION_CERTIFICATE.py"
SIGMA1, SIGMA0 = 0xFFFFFFFF, 0
FAILS = []


def check(cond, msg):
    if not cond:
        FAILS.append(msg)
        print("  FAIL:", msg)
    return cond


# ---------------------------------------------------------------- Part A
def part_a():
    print("Part A — archived Q65 (re-executes Q64 and Q61), unmodified")
    cwd = os.getcwd()
    os.chdir(ROOT)
    sys.path.insert(0, ROOT)
    t0 = time.time()
    try:
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                g65 = runpy.run_path(os.path.join(ROOT, Q65))
        except SystemExit as e:
            check(e.code in (0, None), f"Q65 archived certificate exited {e.code}")
            return None
    finally:
        os.chdir(cwd)
    print(f"  Q65 executed unmodified, all its assertions passed ({time.time() - t0:.1f} s)")
    g64 = g65["G"]
    g61 = g64["G"]
    O = {"1": frozenset(g65["O1"]), "3": frozenset(g65["O3"]), "5": frozenset(g65["O5"]), "X": frozenset(g65["X"])}
    allb = set().union(*O.values())
    check(all(len(o) == 8 for o in O.values()) and len(allb) == 32, "four disjoint branches of 8 classes")
    check(O["1"] == frozenset(g64["W"]), "orbit 1 is Q64's maximising orbit")
    exc = g61["exc"]
    check(all(D in exc for b in "135" for D in O[b]) and not (O["X"] & set(exc)),
          "orbits 1, 3, 5 exceptional (a C3 lift exists); orbit X not")
    return g65, g64, g61, O


# ---------------------------------------------------------------- per-block data
def blk(S, x):
    return int(S[x, 2 * x]), int(S[x, 2 * x | 1]), int(S[x + 32, 2 * x]), int(S[x + 32, 2 * x | 1])


def pref_cmp(l, r):
    return frozenset({0}) if l > r else frozenset({1}) if r > l else frozenset({0, 1})


def members(P):
    out = [0]
    for x, s in enumerate(P):
        out = [b | (v << x) for b in out for v in sorted(s)]
    return out


def size(P):
    n = 1
    for s in P:
        n *= len(s)
    return n


def incube(beta, P):
    return all(((beta >> x) & 1) in P[x] for x in range(32))


# ---------------------------------------------------------------- Part B
def part_b(g65, g64, g61, O):
    print("Part B — per-block reduction of every archived lift principle")
    SH, optimise, raw, cond, lin = g64["SH"], g64["optimise"], g64["raw"], g64["cond"], g64["lin"]
    sigma, index, supp = g61["sigma"], g61["index"], g64["supp"]
    mul, add = (lambda a, c: a * c), (lambda a, c: a + c)
    # B0 lift convention
    for beta in (SIGMA0, SIGMA1, 0x12345678, 0xFFEE77FF):
        s = sigma(beta)
        check(all(s[x] == 2 * x | ((beta >> x) & 1) and s[x + 32] == 2 * x | (1 ^ ((beta >> x) & 1)) for x in range(32)),
              "sigma_beta: x -> 2x + beta_x, x+32 -> 2x + 1 - beta_x")
    check(len(supp) == 40, "im U_h support: 40 words (Q64)")
    PR = {}
    for b, cls in O.items():
        for D in cls:
            S = SH[D]
            idx = [index(h, D) for h in range(64)]
            lik, lnr, U = [], [], []
            for x in range(32):
                a, bb, c, d = blk(S, x)
                check(min(a, bb, c, d) > 0, "every URT block weight positive (Q65)")
                # raw factor: bit 0 -> a*d, bit 1 -> b*c (Q64 raw); cond = raw / ((a+b)(c+d)), same denominator
                check(raw(S, x, 0) == a * d and raw(S, x, 1) == bb * c, "Q64 raw factor = a d | b c")
                check(cond(S, x, 0) == Fr(a * d, (a + bb) * (c + d)) and cond(S, x, 1) == Fr(bb * c, (a + bb) * (c + d)),
                      "Q64 cond factor = raw / ((a+b)(c+d)), denominator independent of the bit")
                check(lin(S, x, 0) == a + d and lin(S, x, 1) == bb + c, "Q64 lin factor = a + d | b + c")
                # bridge: t = sqrt(ad)/(sqrt(ad)+sqrt(bc)); bit 0 has t^2, bit 1 has (1-t)^2; t > 1/2 iff ad > bc
                # admissibility-as-data posterior: raw(x, bit) / (raw(x,0) + raw(x,1)), same order as raw
                post = [Fr(raw(S, x, v), raw(S, x, 0) + raw(S, x, 1)) for v in (0, 1)]
                check(post[0] + post[1] == 1 and (post[0] > post[1]) == (a * d > bb * c), "posterior factor order = raw order")
                lik.append(pref_cmp(a * d, bb * c))
                lnr.append(pref_cmp(a + d, bb + c))
                ok = set()
                for v in (0, 1):
                    if ((idx[x] in supp) == (idx[2 * x | v] in supp)) and ((idx[x + 32] in supp) == (idx[2 * x | (1 ^ v)] in supp)):
                        ok.add(v)
                U.append(frozenset(ok))
            # Lik and Lin cubes = Q64's own optimiser (ties broken to bit 0 there) on this class
            for fn, one, comb, P in ((raw, 1, mul, lik), (cond, Fr(1), mul, lik), (lin, 0, add, lnr)):
                _, beta, ties = optimise(S, fn, one, comb)
                check(ties == sum(len(s) == 2 for s in P) and beta == min(members(P)) if size(P) <= 4096 else False,
                      "per-block cube = Q64 optimise (argmax with ties)")
            # U: a lift preserves supp iff each block maps supp to supp; brute-force check on the C3 / Lik lifts
            for beta in {SIGMA0, SIGMA1, min(members(lik))}:
                s = sigma(beta)
                whole = all((idx[h] in supp) == (idx[s[h]] in supp) for h in range(64))
                check(whole == incube(beta, U), "U per-block condition = whole-lift support preservation")
            PR[D] = {"Lik": lik, "Lin": lnr, "U": U}
    # Q65's own reductions, re-read from its objects: raw argmax = cond argmax on all 768 classes; ev = orbit 5
    res, rawopt = g64["res"], g65["rawopt"]
    check(all(rawopt[D][1:] == res[D][1:] for D in g64["classes"]), "Q65: raw and cond argmax (with ties) agree, 768 classes")
    print("  B: Lik (raw, cond, L_n, Doob, bridge, Bayes mode, admissibility-as-data posterior mode) = per-block ad vs bc;"
          " Lin = a+d vs b+c; U = per-block support condition; all cross-checked against Q64's optimiser")
    return PR


# ---------------------------------------------------------------- Part C
NAMES = ("Lik", "Lin", "C3", "Fix", "U")


def conj_set(D, S, PR, exc, fixset):
    cubes = [PR[D][k] for k in S if k in ("Lik", "Lin", "U")]
    if "C3" in S or "Fix" in S:
        fin = None
        if "C3" in S:
            fin = {exc[D][2]} if D in exc else set()
        if "Fix" in S:
            fin = set(fixset) if fin is None else fin & fixset
        return len([b for b in fin if all(incube(b, P) for P in cubes)]), sorted(b for b in fin if all(incube(b, P) for P in cubes))
    P = [frozenset({0, 1}) for _ in range(32)]
    for Q in cubes:
        P = [p & q for p, q in zip(P, Q)]
    n = size(P)
    return n, (members(P) if n <= 16 else None)


def expected(b, S):
    S = set(S)
    if b == "1":
        return {frozenset({"Fix"}): 64, frozenset({"U"}): 4096, frozenset({"Fix", "U"}): 2}.get(frozenset(S), 1)
    if b == "3":
        return 0 if "U" in S else 64 if S == {"Fix"} else 1
    if b == "5":
        if "U" in S or ("Lin" in S and S & {"Lik", "C3", "Fix"}):
            return 0
        return 64 if S == {"Fix"} else 1
    if "C3" in S:
        return 0
    if S == {"Fix"}:
        return 64
    if S == {"U"}:
        return 4096
    return 16 if S <= {"Lik", "Lin"} else 0


def part_c(g64, g61, O, PR):
    print("Part C — CLASSIFICATION: Sigma_b under every conjunction of {Lik, Lin, C3, Fix, U}")
    exc, fix8 = g61["exc"], g61["fix8"]
    sigma, beta_of, ctype = g61["sigma"], g61["beta_of"], g61["ctype"]
    Iact, Ract, Sact, Id, Rd, Sd, clsof = (g61[k] for k in ("Iact", "Ract", "Sact", "Id", "Rd", "Sd", "clsof"))
    fixset = set(fix8)
    check(len(fixset) == 64 and SIGMA0 in fixset and SIGMA1 in fixset, "Fix: 64 lifts, contains sigma_0 and sigma_1 (Q61)")
    subsets = [S for r in range(1, 6) for S in combinations(NAMES, r)]
    check(len(subsets) == 31, "31 non-empty conjunctions")
    table = {}
    lin5 = {}
    for b, cls in O.items():
        for S in subsets:
            got = {D: conj_set(D, S, PR, exc, fixset) for D in cls}
            sizes = {n for n, _ in got.values()}
            check(len(sizes) == 1, f"orbit {b} {'&'.join(S)}: size constant on the orbit")
            n = next(iter(sizes))
            table[(b, S)] = n
            check(n == expected(b, S), f"orbit {b} {'&'.join(S)}: size {n} != {expected(b, S)}")
            if n == 1:
                vals = {m[0] for _, m in got.values()}
                if b in "13" or (b == "5" and "Lin" not in S):
                    check(vals == {SIGMA1}, f"orbit {b} {'&'.join(S)}: the lift is sigma_1")
                elif b == "5":
                    check(vals == {0xFFEE77FF, 0xBBFFFFDD}, f"orbit 5 {'&'.join(S)}: the two Lin lifts")
                    lin5 = {D: m[0] for D, (_, m) in got.items()}
        print(f"  orbit {b}: " + ", ".join(f"{'&'.join(S)}={table[(b, S)]}" for S in subsets if len(S) <= 2))
    # orbit 1, Fix & U: sigma_1 and one more
    f1u = {tuple(conj_set(D, ("Fix", "U"), PR, exc, fixset)[1]) for D in O["1"]}
    check(f1u == {(0x7FDFFBFE, SIGMA1)}, "orbit 1: Fix & U = {sigma_1, 0x7fdffbfe}")
    # orbit 5, Lin lifts: 4 + 4 classes, not in Fix, cycle type (4,12,12,36)
    check(Counter(lin5.values()) == Counter({0xFFEE77FF: 4, 0xBBFFFFDD: 4}), "orbit 5 Lin: 0xffee77ff on 4 classes, 0xbbffffdd on 4")
    check(all(v not in fixset for v in lin5.values()), "orbit 5 Lin lifts are not <I,R,S>-fixed")
    check({ctype(sigma(v)) for v in lin5.values()} == {(4, 12, 12, 36)} and ctype(sigma(SIGMA1)) == (4, 12, 12, 12, 12, 12),
          "cycle types: Lin lifts (4,12,12,36); sigma_1 (4,12^5)")
    # orbit X: Lik cube = Lin cube, 16 lifts
    check(all(PR[D]["Lik"] == PR[D]["Lin"] for D in O["X"]), "orbit X: Lik and Lin give the same 16 lifts")
    check(all(PR[D]["Lik"] == PR[D]["Lin"] for b in "13" for D in O[b]), "orbits 1, 3: Lik = Lin")
    # covariance under <I,R,S> (Q24): (D, set) -> (op D, op set), for Lik, Lin (all branches) and U (orbits 1, X)
    for kind, branches in (("Lik", "135X"), ("Lin", "135X"), ("U", "1X")):
        ok = True
        for b in branches:
            for D in O[b]:
                M = members(PR[D][kind])
                for dop, lop in ((Id, Iact), (Rd, Ract), (Sd, Sact)):
                    D2 = clsof(dop(D))
                    if D2 not in PR:
                        ok = False
                        continue
                    T = {beta_of(lop(sigma(v))) for v in M}
                    ok &= T == set(members(PR[D2][kind])) if kind != "U" else all(incube(v, PR[D2]["U"]) for v in T) and len(T) == size(PR[D2]["U"])
        check(ok, f"{kind}: covariant under <I,R,S> on orbits {branches}")
    print("  covariance: Lik, Lin on all four branches and U on orbits 1, X map onto themselves under I, R, S")
    return table


# ---------------------------------------------------------------- Part D
def part_d(g64, g61, O, PR):
    print("Part D — the tie theorem and the 16 tied lifts on orbit X")
    SH, res, classes = g64["SH"], g64["res"], g64["classes"]
    sigma, ctype = g61["sigma"], g61["ctype"]
    dist, kinds, bad = Counter(), Counter(), 0
    for D in classes:
        r1 = [x for x in range(32) if (lambda a, b, c, d: a * d == b * c)(*blk(SH[D], x))]
        bad += len(r1) != res[D][2]
        dist[len(r1)] += 1
        for x in r1:
            a, b, c, d = blk(SH[D], x)
            kinds["rows" if (a, b) == (c, d) else "cols" if (a, c) == (b, d) else "proportional"] += 1
    check(bad == 0, "all 768 classes: number of Lik ties = number of rank-1 blocks")
    check(sorted(dist.items()) == [(0, 88), (2, 136), (4, 240), (6, 160), (8, 80), (10, 48), (12, 16)],
          "distribution of rank-1 blocks per class")
    check(kinds == Counter({"rows": 2064, "cols": 944, "proportional": 496}), "rank-1 block kinds")
    uniq = Counter(res[D][1] for D in classes if res[D][2] == 0)
    check(sum(uniq.values()) == 88 and uniq[SIGMA1] == 24 and uniq[SIGMA0] == 16, "88 classes with a unique Lik lift; sigma_1 on 24, sigma_0 on 16")
    check({D for D in classes if res[D][2] == 0 and res[D][1] == SIGMA1} == O["1"] | O["3"] | O["5"],
          "the 24 classes with unique Lik lift sigma_1 are exactly orbits 1, 3, 5")
    print(f"  768 classes: Lik ties = rank-1 blocks (ad = bc); rank-1 blocks per class {sorted(dist.items())}; "
          f"kinds {dict(kinds)}; unique Lik lift on 88 classes (sigma_1 on orbits 1, 3, 5 exactly)")
    # orbits 1, 3, 5: no rank-1 block
    check(all(PR[D]["Lik"][x] != frozenset({0, 1}) for b in "135" for D in O[b] for x in range(32)), "orbits 1, 3, 5: no tie")
    # orbit X: four tied blocks, paired x <-> 31 - x, identical rows or identical columns
    pats = set()
    for D in O["X"]:
        ties = [x for x in range(32) if PR[D]["Lik"][x] == frozenset({0, 1})]
        check(len(ties) == 4 and sorted(31 - x for x in ties) == ties, "orbit X: 4 tied blocks, closed under x -> 31 - x")
        kk = []
        for x in ties:
            a, b, c, d = blk(SH[D], x)
            kk.append("rows" if (a, b) == (c, d) else "cols" if (a, c) == (b, d) else "other")
            check(sorted((a, b, c, d)) == [2, 2, 5, 5], "orbit X tied block entries {2,2,5,5}")
        check(sorted(kk) == ["cols", "cols", "rows", "rows"], "orbit X: two identical-row and two identical-column blocks")
        pats.add(tuple(ties))
        # symmetric per-block functionals tie: at identical rows (a,d) and (b,c) are swaps; at identical columns equal
        for x in ties:
            a, b, c, d = blk(SH[D], x)
            check(sorted((a, d)) == sorted((b, c)), "matched pairs {a,d} = {b,c}: every symmetric F(w_x, w_x+32) ties")
    check(pats == {(7, 9, 22, 24), (3, 13, 18, 28)}, "tied-bit patterns {7,9,22,24} and {3,13,18,28}")
    ct = {D: Counter(ctype(sigma(v)) for v in members(PR[D]["Lik"])) for D in O["X"]}
    check(len({tuple(sorted(c.items())) for c in ct.values()}) == 1, "cycle-type census of the 16 constant on orbit X")
    c = next(iter(ct.values()))
    check(sum(c.values()) == 16 and len(c) == 9, "16 lifts, 9 cycle types")
    ncyc = Counter()
    lmax = Counter()
    for t, m in c.items():
        ncyc[len(t)] += m
        lmax[max(t)] += m
    check((min(ncyc), max(ncyc), max(lmax), min(lmax)) == (5, 8, 40, 20), "cycle-type extreme values 5, 8, 40, 20")
    check(ncyc[min(ncyc)] == 2 and ncyc[max(ncyc)] == 2 and lmax[max(lmax)] == 2 and lmax[min(lmax)] == 4,
          "cycle-type extremes: fewest cycles 2 lifts, most cycles 2, longest cycle 2, shortest longest-cycle 4")
    print(f"  orbit X: tied bits {sorted(pats)}; entries {{2,2,5,5}}; two identical-row + two identical-column blocks; "
          f"16 lifts in 9 cycle types {dict(sorted(c.items(), key=lambda kv: -kv[1]))}")
    print(f"  no cycle-type extremum is unique: fewest cycles ({min(ncyc)}) {ncyc[min(ncyc)]} lifts, most ({max(ncyc)}) "
          f"{ncyc[max(ncyc)]}, longest cycle ({max(lmax)}) {lmax[max(lmax)]}, smallest longest cycle ({min(lmax)}) {lmax[min(lmax)]}")


# ---------------------------------------------------------------- Part E
LAMX = 0x66999966


def fscore(S, beta, kind):
    tot = 1 if kind == "Lik" else 0
    for x in range(32):
        a, b, c, d = blk(S, x)
        v = (beta >> x) & 1
        if kind == "Lik":
            tot *= a * d if v == 0 else b * c
        else:
            tot += a + d if v == 0 else b + c
    return tot


def constrained_cube(S, U, kind):
    """argmax of a per-block functional over the per-block set U: forced blocks keep their bit, free blocks compare."""
    if any(len(s) == 0 for s in U):
        return None
    P = []
    for x in range(32):
        if len(U[x]) == 1:
            P.append(frozenset(U[x]))
            continue
        a, b, c, d = blk(S, x)
        l, r = (a * d, b * c) if kind == "Lik" else (a + d, b + c)
        P.append(pref_cmp(l, r))
    return P


def constrained_fin(S, F, kind):
    if not F:
        return []
    sc = {f: fscore(S, f, kind) for f in F}
    m = max(sc.values())
    return sorted(f for f in F if sc[f] == m)


def part_e(g64, g61, O, PR):
    print("Part E — constrained composites F|C = argmax over C of F, F in {Lik, Lin}, C in {U, Fix, Fix&U}")
    SH, fix8, sigma, ctype = g64["SH"], g61["fix8"], g61["sigma"], g61["ctype"]
    fixset = set(fix8)
    for b, cls in O.items():
        for D in cls:
            S, U, L = SH[D], PR[D]["U"], PR[D]["Lik"]
            FU = [f for f in fixset if incube(f, U)]
            check(constrained_cube(S, U, "Lik") == constrained_cube(S, U, "Lin"), f"orbit {b}: Lik|U = Lin|U as sets")
            for kind in ("Lik", "Lin"):
                cu = constrained_cube(S, U, kind)
                cf = constrained_fin(S, fixset, kind)
                cfu = constrained_fin(S, FU, kind)
                if b == "1":
                    check(cu is not None and members(cu) == [SIGMA1], f"orbit 1 {kind}|U = sigma_1 (Q73 Part 4 for Lik)")
                    check(cf == [SIGMA1] and cfu == [SIGMA1], f"orbit 1 {kind}|Fix = {kind}|Fix&U = sigma_1")
                elif b in "35":
                    check(cu is None and cfu == [], f"orbit {b} {kind}|U, {kind}|Fix&U empty (U empty)")
                    check(cf == [SIGMA1], f"orbit {b} {kind}|Fix = sigma_1")
                else:
                    M = set(members(cu))
                    check(len(M) == 16 and all(incube(v, U) for v in M) and not (M & set(members(L))),
                          f"orbit X {kind}|U: 16 lifts inside U, disjoint from the unconstrained 16")
                    check([x for x in range(32) if len(cu[x]) == 2] == [x for x in range(32) if len(L[x]) == 2],
                          "orbit X: the U-constrained ties are the same four rank-1 blocks")
                    check(cf == [LAMX], f"orbit X {kind}|Fix = 0x66999966, unique")
                    check(cfu == [], "orbit X: Fix & U empty")
            # exact margins of the symmetry-first likelihood
            sc = sorted({fscore(S, f, "Lik") for f in fixset}, reverse=True)
            n2 = sum(1 for f in fixset if fscore(S, f, "Lik") == sc[1])
            best = 1
            for x in range(32):
                a, bb, c, d = blk(S, x)
                best *= max(a * d, bb * c)
            PR[D]["E"] = (Fr(sc[0], sc[1]), n2, Fr(fscore(S, cf[0] if b != "X" else LAMX, "Lik"), best))
    marg = {b: {PR[D]["E"] for D in cls} for b, cls in O.items()}
    check(all(len(v) == 1 for v in marg.values()), "margins constant on each orbit")
    m = {b: next(iter(v)) for b, v in marg.items()}
    check(m["X"] == (Fr(36, 25), 1, Fr(1, 400)), "orbit X: Lik|Fix margin 36/25 over a unique runner-up; Lik(0x66999966)/max Lik = 1/400")
    check(all(m[b][2] == 1 and m[b][0] > 1 for b in "135"), "orbits 1, 3, 5: sigma_1 is the unconstrained maximum too")
    check((m["1"][0], m["3"][0], m["5"][0]) == (Fr(6561, 256), Fr(81, 16), Fr(59049, 1024)),
          "Lik|Fix margins: orbit 1 3^8/2^8, orbit 3 3^4/2^4, orbit 5 3^10/2^10")
    linX = {(fscore(SH[D], LAMX, "Lin"), sum(max(blk(SH[D], x)[0] + blk(SH[D], x)[3], blk(SH[D], x)[1] + blk(SH[D], x)[2])
                                            for x in range(32)), sorted({fscore(SH[D], f, "Lin") for f in fixset})[-2])
            for D in O["X"]}
    check(linX == {(296, 312, 292)}, "orbit X: Lin(0x66999966) = 296, unconstrained Lin max 312, Lin|Fix runner-up 292")
    check(LAMX in fixset and ctype(sigma(LAMX)) == (1, 1, 2, 3, 3, 4, 4, 4, 6, 12, 12, 12) and bin(LAMX).count("1") == 16,
          "0x66999966: <I,R,S>-fixed, cycle type (1,1,2,3,3,4^3,6,12^3), 16 one-bits")
    print(f"  orbit 1: Lik|U = Lin|U = Lik|Fix = Lin|Fix = Fix&U-constrained = sigma_1; Lik|Fix margin {m['1'][0]}")
    print(f"  orbits 3, 5: Lik|Fix = Lin|Fix = sigma_1 (margins {m['3'][0]}, {m['5'][0]}); every U-constraint empty")
    print(f"  orbit X: Lik|U = Lin|U = 16 lifts (the Q73 Part 4 carrier-pinched bridge does not break the tie);")
    print(f"           Lik|Fix = Lin|Fix = 0x66999966 on all 8 classes, margin {m['X'][0]} over a unique runner-up,")
    print(f"           at likelihood {m['X'][2]} of the unconstrained maximum; Lin 296 vs 312")
    return m


def main() -> int:
    t0 = time.time()
    A = part_a()
    if A is None:
        print("\nFAILED: Part A")
        return 1
    g65, g64, g61, O = A
    PR = part_b(g65, g64, g61, O)
    part_c(g64, g61, O, PR)
    part_d(g64, g61, O, PR)
    part_e(g64, g61, O, PR)
    print()
    print("SUMMARY  Sigma_b under {Lik, Lin, C3, Fix, U} and all 31 conjunctions, exact, on all 32 classes of B:")
    print("SUMMARY  orbit 1: every conjunction contains sigma_1; Lik = Lin = C3 = {sigma_1}; Fix&U = {sigma_1, 0x7fdffbfe}")
    print("SUMMARY  orbit 3: Lik = Lin = C3 = {sigma_1}; U is empty (no lift preserves the im U_h support)")
    print("SUMMARY  orbit 5: Lik = C3 = {sigma_1}; Lin = {0xffee77ff | 0xbbffffdd}, disjoint from Lik, C3, Fix; U empty")
    print("SUMMARY  orbit X: Lik = Lin = 16 lifts; every other conjunction is empty; no conjunction gives one lift")
    print("SUMMARY  tie theorem: Lik ties exactly at rank-1 blocks (all 768 classes); on X the 4 tied blocks have")
    print("SUMMARY  identical rows or columns, so every symmetric per-block functional of S_D is tied there")
    print("SUMMARY  symmetry first, then likelihood (argmax of Lik or Lin over the 64 <I,R,S>-fixed lifts) gives one lift")
    print("SUMMARY  on every branch: sigma_1 on orbits 1, 3, 5; 0x66999966 on orbit X (cost 1/400 in likelihood there)")
    print(f"total {time.time() - t0:.1f} s")
    if FAILS:
        print(f"\nFAILED: {len(FAILS)} check(s)")
        return 1
    print("\nPASS (lift fibre Sigma_b over B = {1, 3, 5, X} classified as stated)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
