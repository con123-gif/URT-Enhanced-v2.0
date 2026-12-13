#!/usr/bin/env python3
"""s2.gate_a_ft2_not_rho2_symmetry -- certificate (P2.2, base slot).  Exits non-zero on failure.

Question (s2 RESUME, 2026-12-13): all four recorded base orbits B = {1, 3, 5, X} satisfy FT2 ("rho^2 permutes the
pulled-back frames").  Is that because the four conditioning objectives are invariant under D -> D o rho^2?

Part A  OBSTRUCTION.  No.  The archived Q65 certificate is executed unmodified (base orbits and the strict
        uniqueness of every maximiser).  For every recorded premise the unique maximising Q24 orbit is NOT
        rho^2-stable, so no objective is rho^2-invariant.  Exact invariance counts on the 768 classes are recomputed
        from the engine's S_D.  D -> D o rho^2 does not even preserve the Q24 partition (rho^3 does).
Part B  LEMMA.  The digit action of the twirl group G_D = D^-1 A5 D is the stabiliser in A6 of the pulled-back
        total T_D, for all 768 classes.  rho^2 is even, rho, rho^3, rho^5 are odd.  Hence FT2 <=> rho^2 lies in the
        digit action of G_D, and FT (rho itself) is never realised by an element of the twirl group.
Part C  REDUCTION.  R = digit reversal acts on the 6 totals as one transposition fixing T0, T_a, T_b and one total
        T_c of rho's 3-orbit.  T is constant on a Q24 orbit iff R fixes it: 64 single-total orbits (16 per
        R-fixed total), 32 mixed (4 + 4).  FT2 = the 48 single-total orbits on T0, T_a, T_b.
Part D  DEAD END.  URT-edge mass m(D) = sum of S_D over the 128 URT edges does not separate FT2: non-FT2
        classes reach 656, above orbits 1 (520) and X (480).
Part E  CLASSIFICATION.  D o sigma_0 = D o rho; D o sigma_1 = D o rho with the wrapped digit's sign flipped.
        sigma_0, sigma_1 are symmetries of no S_D; sigma_0^2 of exactly the 24 rho^2-fixed classes (outside B);
        sigma_1^2 of exactly 24 classes = the record orbits 1, 3, 5 (X excluded).  The objectives are not
        sigma_1^2-invariant either.  X's class-fixing two-step rotation has sign pattern 54, not a lift square.
Part F  CLASSIFICATION on B.  Each class of orbits 1, 3, 5 has the unique maximising lift sigma_1 and S_D is
        symmetric under its square (not under sigma_1).  On X the 16 tied maximising lifts, and their squares, are
        symmetries of no S_D.

Exact throughout: integer S_D from the engine, Fractions, integer combinatorics.  No measured value, no fitted
number; delta_star and delta_cl do not enter.
"""
from __future__ import annotations

import contextlib
import io
import os
import runpy
import sys
import time
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations
from math import prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
Q65 = "research_archive/2026-11-13_q65_horizon_conditioned_selection/Q65_HORIZON_SELECTION_CERTIFICATE.py"
NCHK = 0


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
    S = H.twirled_chronologies()
    orbs = H.q24_orbits()
    orb_of = {D: i for i, o in enumerate(orbs) for D in o}
    check(len(C) == 768 and len(orbs) == 96, "768 proper-A5 classes, 96 Q24 orbits (engine)")

    # ------------------------------------------------------------------ totals, rho, R (integer combinatorics)
    duads = [frozenset(d) for d in combinations(range(6), 2)]
    synth = [frozenset(s) for s in combinations(duads, 3) if len(set().union(*s)) == 6]
    totals = [frozenset(t) for t in combinations(synth, 5) if len(set().union(*t)) == 15]
    check(len(totals) == 6, "6 synthematic totals on the 6 digits")
    act = lambda p, T: frozenset(frozenset(frozenset(p[x] for x in d) for d in s) for s in T)
    rho = lambda k: tuple((j + k) % 6 for j in range(6))
    Rp = tuple(5 - j for j in range(6))
    T0 = [T for T in totals if act(rho(1), T) == T]
    check(len(T0) == 1, "rho fixes exactly one total T0")
    T0 = T0[0]

    # pulled-back frame total T_D, as in s2.gate_a_moduli_space Part B (geometry from the engine)
    from cathedral_engine import geometry
    from cathedral_engine.fields import PHI
    P = geometry.vertices("icosahedron")
    AP = geometry.antipodal_pairs()
    zero = 0 * PHI
    dot = lambda u, v: sum((a * b for a, b in zip(u, v)), zero)
    adj = lambda i, j: dot(P[i], P[j]) == PHI
    bis = {}
    for a, b in combinations(range(6), 2):
        u = AP[a][0]
        nb = [v for v in AP[b] if adj(u, v)]
        assert len(nb) == 1
        bis[frozenset((a, b))] = tuple(x + y for x, y in zip(P[u], P[nb[0]]))
    frames = []
    for p in bis:
        f = frozenset([p] + [q for q in bis if q != p and dot(bis[p], bis[q]) == zero])
        if f not in frames:
            frames.append(f)
    TOTAL = frozenset(frames)
    check(len(frames) == 5, "the 15 bisectors of axis pairs form 5 orthogonal frames (the A5-invariant total)")

    def pulled(D):
        inv = {D[j] // 2: j for j in range(6)}
        return frozenset(frozenset(frozenset(inv[x] for x in p) for p in f) for f in TOTAL)

    TD = {D: pulled(D) for D in C}
    FT2 = {D for D in C if act(rho(2), TD[D]) == TD[D]}
    check(len(FT2) == 384, "FT2 (rho^2 fixes T_D) holds on 384 classes (as in s2.gate_a_moduli_space)")

    # ------------------------------------------------------------------ Part A: the archived base, executed
    print("Part A: is any recorded conditioning objective invariant under D -> D o rho^2?")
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
    print(f"     archived Q65 certificate executed unmodified ({time.time() - t1:.1f} s): every maximiser below is strict")
    O = {"1": frozenset(g65["O1"]), "3": frozenset(g65["O3"]), "5": frozenset(g65["O5"]), "X": frozenset(g65["X"])}
    check(all(len(v) == 8 and v <= set(C) for v in O.values()), "Q65 base B: four orbits of 8 engine classes")
    check(all(O[b] <= FT2 for b in O), "all of B lies in FT2 (the fact under test)")

    rot = lambda D, k: tuple(D[(j + k) % 6] for j in range(6))      # (D o rho^k)[j] = D[j + k]
    phi = {k: {D: H.class_of(rot(D, k)) for D in C} for k in (1, 2, 3)}
    for k in (1, 2, 3):
        check(sorted(phi[k].values()) == sorted(C), f"D -> D o rho^{k} is a bijection of the 768 classes")
    check(all(TD[phi[2][D]] == act(rho(4), TD[D]) for D in C), "T_{D o rho^2} = rho^-2 T_D on all classes")
    pres = {k: all(len({orb_of[phi[k][D]] for D in o}) == 1 for o in orbs) for k in (1, 2, 3)}
    check(pres == {1: False, 2: False, 3: True}, "rho^3 preserves the Q24 partition; rho and rho^2 do not")
    check(sum(phi[2][D] == D for D in C) == 24, "rho^2 fixes exactly 24 classes")
    for b in "135X":
        img = Counter(orb_of[phi[2][D]] for D in O[b])
        check(not (set(phi[2][D] for D in O[b]) & O[b]) and sorted(img.values()) == [4, 4],
              f"base orbit {b}: its rho^2-image is disjoint from it, split 4 + 4 over two other Q24 orbits")
    # Each recorded premise has a unique (strict) maximising Q24 orbit (Q65, executed above).  Since that orbit is
    # not rho^2-stable, f(D o rho^2) < f(D) on it, so no objective is rho^2-invariant.
    premises = [("Q64 one-step likelihood / Q65 n = 1, 2", "1"), ("Q65 uniform-marginal bridge", "1"),
                ("Q65 one-step Bayes marginal Z_D and conditional mode", "1"), ("Q65 n-step, n = 3..11", "3"),
                ("Q65 n-step, n = 12..30, and the Doob limit", "X"), ("Q65 admissibility as data (evidence, P(adm))", "5")]
    for nm, b in premises:
        check(not ({phi[2][D] for D in O[b]} <= O[b]), f"{nm}: unique maximiser orbit {b} is not rho^2-stable, so the objective is not rho^2-invariant")

    # exact invariance counts, recomputed from the engine's integer S_D (Q64/Q65 formulas)
    def raw(Sm, x, b):
        base = (2 * x) % 64
        return int(Sm[x, base | b]) * int(Sm[x + 32, base | (1 ^ b)])

    obj = {}
    for D in C:
        Sm = S[D]
        rawopt = prod(max(raw(Sm, x, 0), raw(Sm, x, 1)) for x in range(32))
        adm = prod(int(Sm[h, (2 * h) % 64]) + int(Sm[h, (2 * h) % 64 + 1]) for h in range(64))
        ev = prod(raw(Sm, x, 0) + raw(Sm, x, 1) for x in range(32))
        Mi = [[((2 * h + b) % 64, int(Sm[h, (2 * h + b) % 64])) for b in (0, 1)] for h in range(64)]
        u, Ln = [1] * 64, []
        for n in range(1, 31):
            un = [sum(w * u[k] for k, w in Mi[h]) for h in range(64)]
            Ln.append(rawopt * Fr(prod(u), prod(un)))
            u = un
        obj[D] = {"L1": H.conditioned_likelihood(Sm)[0], "adm": adm, "ev": ev, "Ln": tuple(Ln)}
    check(all(obj[D]["L1"] == obj[D]["Ln"][0] for D in C), "horizon n = 1 reproduces the Q64 likelihood on all classes")
    top = lambda f: frozenset(D for D in C if f(D) == max(f(E) for E in C))
    check(top(lambda D: obj[D]["L1"]) == O["1"] and top(lambda D: obj[D]["Ln"][4]) == O["3"]
          and top(lambda D: obj[D]["Ln"][29]) == O["X"] and top(lambda D: obj[D]["ev"]) == O["5"]
          and top(lambda D: obj[D]["adm"]) == O["5"], "engine recomputation gives Q65's four maximisers (n=1, n=5, n=30, evidence, P(adm))")
    inv = {nm: sum(obj[phi[2][D]][nm] == obj[D][nm] for D in C) for nm in ("L1", "Ln", "adm", "ev")}
    check(inv == {"L1": 24, "Ln": 24, "adm": 24, "ev": 128},
          "classes with f(D o rho^2) = f(D): L1 24, (L_1..L_30) 24, P(adm) 24, evidence 128, of 768")
    fixed = {D for D in C if phi[2][D] == D}
    check(all(obj[phi[2][D]]["L1"] == obj[D]["L1"] for D in fixed) and
          {D for D in C if obj[phi[2][D]]["L1"] == obj[D]["L1"]} == fixed,
          "the likelihood is rho^2-invariant exactly on the 24 rho^2-fixed classes")

    # ------------------------------------------------------------------ Part B: FT2 = rho^2 in the twirl group
    print("Part B: the digit action of the twirl group G_D = D^-1 A5 D")
    acts = H.a5_axis_actions()
    sign = lambda p: (-1) ** sum(1 for i in range(6) for j in range(i + 1, 6) if p[i] > p[j])
    from itertools import permutations
    A6 = [p for p in permutations(range(6)) if sign(p) == 1]
    stab = {T: frozenset(p for p in A6 if act(p, T) == T) for T in totals}
    check(all(len(v) == 60 for v in stab.values()), "each total has stabiliser of order 60 in A6 (a transitive A5)")

    def gpos(D):
        ax = [x // 2 for x in D]
        iv = {a: j for j, a in enumerate(ax)}
        return frozenset(tuple(iv[t[ax[j]]] for j in range(6)) for t, _ in acts)

    GP = {D: gpos(D) for D in C}
    check(all(GP[D] == stab[TD[D]] for D in C), "for all 768 classes the digit action of G_D is exactly Stab_A6(T_D)")
    check([sign(rho(k)) for k in range(6)] == [1, -1, 1, -1, 1, -1], "rho^2, rho^4 are even; rho, rho^3, rho^5 are odd")
    check({D for D in C if rho(2) in GP[D]} == FT2 == {D for D in C if rho(4) in GP[D]},
          "FT2 <=> rho^2 (equivalently rho^4) is the digit action of an element of G_D (all 768 classes)")
    check(not any(rho(k) in GP[D] for D in C for k in (1, 3, 5)),
          "no element of any twirl group acts on the digits by rho, rho^3 or rho^5: FT is never a twirl symmetry")

    # ------------------------------------------------------------------ Part C: R on totals, Q24 orbits by total
    print("Part C: digit reversal R on the totals and the Q24 orbits")
    moved = [T for T in totals if act(Rp, T) != T]
    rho_orbit = lambda T: {act(rho(k), T) for k in range(6)}
    three = [T for T in totals if len(rho_orbit(T)) == 3]
    two = [T for T in totals if len(rho_orbit(T)) == 2]
    check(len(moved) == 2 and act(Rp, moved[0]) == moved[1] and set(moved) <= set(three),
          "R acts on the 6 totals as one transposition, inside rho's 3-orbit")
    Tc = [T for T in three if T not in moved]
    check(len(Tc) == 1 and all(act(Rp, T) == T for T in [T0] + two), "R fixes T0, T_a, T_b and one total T_c of the 3-orbit")
    check(all({TD[D] for D in o} in ({TD[min(o)]}, {TD[min(o)], act(Rp, TD[min(o)])}) for o in orbs),
          "the totals on a Q24 orbit are {T_D, R T_D}")
    single = [o for o in orbs if len({TD[D] for D in o}) == 1]
    mixed = [o for o in orbs if len({TD[D] for D in o}) == 2]
    check(len(single) == 64 and len(mixed) == 32 and all(sorted(Counter(TD[D] for D in o).values()) == [4, 4] for o in mixed),
          "Q24 orbits: 64 single-total (R-fixed totals), 32 mixed (4 + 4 on the R-swapped pair)")
    per = Counter(TD[min(o)] for o in single)
    check(sorted(per.values()) == [16] * 4 and per[Tc[0]] == 16, "16 single-total orbits on each of T0, T_a, T_b, T_c")
    ft2_orbs = [o for o in orbs if o <= FT2]
    check(len(ft2_orbs) == 48 and all(o in single and TD[min(o)] != Tc[0] for o in ft2_orbs),
          "FT2 = the 48 single-total orbits on T0, T_a, T_b; outside it: 32 mixed + 16 on T_c")

    # ------------------------------------------------------------------ Part D: URT-edge mass does not separate
    print("Part D: URT-edge mass (dead end)")
    mass = {D: sum(int(S[D][h, (2 * h) % 64]) + int(S[D][h, (2 * h) % 64 + 1]) for h in range(64)) for D in C}
    mB = {b: {mass[D] for D in O[b]} for b in O}
    check(mB == {"1": {520}, "3": {800}, "5": {848}, "X": {480}}, "URT-edge mass on B: orbit 1 520, 3 800, 5 848, X 480")
    mx = max(mass[D] for D in C if D not in FT2)
    check(mx == 656 and mx > 520 > 480, "non-FT2 classes reach mass 656 > 520 (orbit 1) > 480 (X): mass does not explain B in FT2")
    check(max(mass.values()) == 848, "the global mass maximum 848 is orbit 5's")

    # ------------------------------------------------------------------ Part E: the selected lift's square
    print("Part E: the lifts sigma_0, sigma_1 as signed digit rotations, and sigma_1^2 as a chronology symmetry")
    import numpy as np
    s0 = H.sigma_lift(H.SIGMA0_BETA)
    s1 = H.sigma_lift(H.SIGMA1_BETA)
    sq = lambda s: tuple(s[s[h]] for h in range(64))
    sgn = lambda D, e: tuple(x ^ ((e >> j) & 1) for j, x in enumerate(D))

    def compose(D, s):
        """the signed dictionary D' with index(h, D') = index(s(h), D), if there is one"""
        f = [H.index(s[h], D) for h in range(64)]
        Dp = []
        for i in range(6):
            diff = f[1 << i] ^ f[0]
            if bin(diff).count("1") != 1:
                return None
            ax = diff.bit_length() - 1
            Dp.append(2 * ax + ((f[0] >> ax) & 1))
        Dp = tuple(Dp)
        return Dp if all(H.index(h, Dp) == f[h] for h in range(64)) else None

    check(all(compose(D, s0) == rot(D, 1) for D in C), "D o sigma_0 = D o rho: the plain digit rotation (all 768 classes)")
    check(all(compose(D, s1) == sgn(rot(D, 1), 32) for D in C),
          "D o sigma_1 = (D o rho) with the wrapped digit's sign flipped (eps = 32), all classes")
    check(all(compose(D, sq(s1)) == sgn(rot(D, 2), 48) for D in C), "D o sigma_1^2 = (D o rho^2) with eps = 48")
    symS = lambda D, s: bool(np.array_equal(S[D][np.ix_(list(s), list(s))], S[D]))
    sym = {nm: frozenset(D for D in C if symS(D, s)) for nm, s in (("s0", s0), ("s0^2", sq(s0)), ("s1", s1), ("s1^2", sq(s1)))}
    check(sym["s0"] == sym["s1"] == frozenset(), "sigma_0 and sigma_1 are symmetries of no twirled chronology S_D (768 classes)")
    Bset = O["1"] | O["3"] | O["5"] | O["X"]
    s02_orbs = [o for o in orbs if o & sym["s0^2"]]
    check(len(sym["s0^2"]) == 24 and len(s02_orbs) == 3 and all(o <= sym["s0^2"] for o in s02_orbs)
          and not (sym["s0^2"] & Bset) and sym["s0^2"] <= FT2,
          "sigma_0^2 (plain rho^2) is a symmetry of S_D on exactly 24 classes: three Q24 orbits, all in FT2, none in B")
    check(sym["s0^2"] == frozenset(D for D in C if phi[2][D] == D),
          "the sigma_0^2-symmetric classes are exactly the 24 rho^2-fixed classes of Part A")
    check(sym["s1^2"] == O["1"] | O["3"] | O["5"],
          "S_D[s h, s k] = S_D[h, k] for s = sigma_1^2 on exactly 24 classes: exactly the record orbits 1, 3, 5 (X excluded)")
    cmap = lambda e, k: {D: H.class_of(sgn(rot(D, k), e)) for D in C}
    p1, p2, q2 = cmap(32, 1), cmap(48, 2), cmap(0, 2)
    stab_of = lambda p: [b for b in "135X" if {p[D] for D in O[b]} == set(O[b])]
    check(stab_of(p1) == ["1"] and stab_of(p2) == ["1", "3", "5"] and stab_of(q2) == [],
          "as class maps: sigma_1 stabilises orbit 1 only, sigma_1^2 orbits 1, 3, 5, plain rho^2 none")
    fix = lambda e: [b for b in "135X" if all(H.class_of(sgn(rot(D, 2), e)) == D for D in O[b])]
    check(fix(15) == ["1", "3", "5"] and fix(54) == ["X"],
          "the signed two-step rotation (rho^2, eps) fixing every class: eps = 15 (= 48 + I) on orbits 1, 3, 5, eps = 54 on X")
    # eps = 54 is not the square of a lift: a lift is (rho, eps') with eps' in {0, 32}, whose squares are 0 and 48
    check({sgn(rot(sgn(rot(tuple(range(0, 12, 2)), 1), e), 1), e) for e in (0, 32)} ==
          {sgn(rot(tuple(range(0, 12, 2)), 2), 0), sgn(rot(tuple(range(0, 12, 2)), 2), 48)},
          "the uniform-sign lifts (rho, 0), (rho, 32) square to (rho^2, 0), (rho^2, 48): X's eps = 54 (or its I/S coset) is neither")
    check(not ({54, 54 ^ 63, 54 ^ 0b101010, 54 ^ 0b010101} & {0, 48}), "54's <I, S> coset {54, 9, 28, 35} avoids 0 and 48")
    invp2 = {nm: sum(obj[p2[D]][nm] == obj[D][nm] for D in C) for nm in ("L1", "Ln", "adm", "ev")}
    check(invp2 == {"L1": 24, "Ln": 24, "adm": 24, "ev": 128},
          "the objectives are not sigma_1^2-invariant either: L1 24, (L_1..L_30) 24, P(adm) 24, evidence 128 of 768")

    # ------------------------------------------------------------------ Part F: each orbit's own maximising lift
    print("Part F: the square of each base class's own maximising lift (raw argmax = every Q65 premise's lift)")

    def max_lifts(D):
        Sm = S[D]
        beta0, tied = 0, []
        for x in range(32):
            v0, v1 = raw(Sm, x, 0), raw(Sm, x, 1)
            beta0 |= (v1 > v0) << x
            if v0 == v1:
                tied.append(x)
        out = []
        for m in range(1 << len(tied)):
            beta = beta0
            for i, x in enumerate(tied):
                beta |= ((m >> i) & 1) << x
            out.append(beta)
        return out

    for b in "135":
        ok = True
        for D in O[b]:
            ls = max_lifts(D)
            s = H.sigma_lift(ls[0])
            ok &= ls == [H.SIGMA1_BETA] and not symS(D, s) and symS(D, sq(s))
        check(ok, f"orbit {b}: every class has the unique maximising lift sigma_1; sigma_1 is not a symmetry of S_D, its square is")
    ok = True
    for D in O["X"]:
        ls = max_lifts(D)
        ok &= len(ls) == 16 and H.SIGMA1_BETA not in ls
        for beta in ls:
            s = H.sigma_lift(beta)
            ok &= not symS(D, s) and not symS(D, sq(s))
    check(ok, "orbit X: 16 tied maximising lifts per class, none is sigma_1, and neither any of them nor its square is a symmetry of S_D")

    print(f"\ns2.gate_a_ft2_not_rho2_symmetry: all {NCHK} checks passed in {time.time() - t0:.1f} s")
    print("OBSTRUCTION: no recorded conditioning objective is invariant under rho^2 or sigma_1^2; no base orbit is rho^2-stable.")
    print("LEMMA: FT2 <=> rho^2 lies in the digit action of the twirl group G_D; FT is never a twirl symmetry.")
    print("CLASSIFICATION: S_D is sigma_1^2-symmetric on exactly the 24 classes of record orbits 1, 3, 5.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
