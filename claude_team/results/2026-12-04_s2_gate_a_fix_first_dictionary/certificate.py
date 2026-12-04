#!/usr/bin/env python3
"""Certificate for s2.gate_a_fix_first_dictionary (P2.2). Exits non-zero on failure and prints what it proved.

Question (s2 lift-fibre result, "what stays open"): "symmetry first, then likelihood" (restrict the lift to the 64
<I,R,S>-fixed lifts of Q61, then maximise) names one lift on every branch. Does it also pick the dictionary?

For every dictionary-selecting functional in the record (Q64, Q65) this certificate computes the Fix-first version
over all 768 A5 classes, exactly, and records which Q24 orbit wins:

  MAP type   F^Fix(D) = max_{sigma in Fix} F(D, sigma)
             Q64 cond (= Q65 L_1), Q64 raw, Q64 lin, Q65 L_n for n = 2..30, the Doob limit, the uniform-marginal
             bridge, and the one-step Bayes conditional mode restricted to Fix.
  sum type   F^Fix(D) = sum_{sigma in Fix} F(D, sigma)
             the one-step Bayes marginal Z_D (P(bijective | D) restricted to Fix) and the Q65 evidence
             P(admissible and bijective | D) restricted to Fix ("admissibility as data", the reading that picks orbit 5).
  lift-free  Q65's P(one step admissible | D) does not depend on the lift, so Fix-first cannot move it.

Part A  Executes the archived Q65 certificate unmodified (it re-executes Q64 and Q61). Checks Fix.
Part B  Per class, the 64 Fix-lift values of raw, cond and lin, exact, plus the unconstrained values (cross-checked
        against Q64/Q65 objects).
Part C  The carry-over lemma, checked: when the unconstrained winner's best lift lies in Fix, Fix-first keeps the
        winner and its score, and every other class can only lose.
Part D  CLASSIFICATION: the Fix-first winner of every functional, with exact (or rigorously bounded) margins.
Part E  Assertions: the Fix-first table, the carry-over sets, the exceptional-pair theorem and its scope census.
Part F  The new branch, orbit 4: its coefficient fibre of K_c = H + c*Abar_Q(D), computed with the exact machinery of
        s2.gate_a_c_fibre (module import only) on the archived Q82 objects (Q82 executed unmodified). The source
        weights (4,2,2,0) on the Fix-first branches.
"""
import contextlib
import importlib.util
import io
import os
import runpy
import sys
import time
from collections import Counter
from fractions import Fraction as Fr
from math import isqrt, log, prod

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
Q65 = "research_archive/2026-11-13_q65_horizon_conditioned_selection/Q65_HORIZON_SELECTION_CERTIFICATE.py"
Q82 = "research_archive/2026-11-13_q82_oriented_source_weights/Q82_ORIENTED_SOURCE_WEIGHTS_CERTIFICATE.py"
CFIBRE = os.path.join(HERE, "..", "2026-12-04_s2_gate_a_c_fibre", "certificate.py")
SIGMA1, SIGMA0 = 0xFFFFFFFF, 0
# orbit 4, Walsh block k -> factorisation of the characteristic polynomial of Abar_Q (primitive integer factors, high -> low)
EXPECT4 = {0: {(1, 0): 1}, 1: {(36, -132, 101): 3}, 2: {(15, -26): 4, (15, -29): 5, (5, -7): 6},
           3: {(20, -31): 4, (20, -29): 4, (10, -17): 6, (10, -13): 6}, 4: {(30, -41): 4, (15, -22): 5, (5, -6): 6},
           5: {(180, -420, 241): 3}, 6: {(1, -1): 1}}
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
    check(all(len(o) == 8 for o in O.values()) and len(set().union(*O.values())) == 32, "four disjoint branches of 8 classes")
    O["4"] = frozenset(D for D in g64["classes"] if g64["orbit_of"].get(D) == 4)
    check(len(O["4"]) == 8 and (0, 2, 5, 7, 10, 9) in O["4"] and not (O["4"] & set().union(O["1"], O["3"], O["5"], O["X"])),
          "Q64 exceptional orbit 4 (contains (0,2,5,7,10,9)) is disjoint from B")
    fix = sorted(set(g61["fix8"]))
    check(len(fix) == 64 and SIGMA0 in fix and SIGMA1 in fix, "Fix: 64 lifts containing sigma_0, sigma_1 (Q61)")
    fs = set(fix)
    check(all((f ^ g) in fs for f in fix for g in fix), "Fix is closed under XOR: an F2-subspace (dimension 6)")
    sigma, beta_of = g61["sigma"], g61["beta_of"]
    check(all(beta_of(op(sigma(f))) == f for f in fix for op in (g61["Iact"], g61["Ract"], g61["Sact"])),
          "every Fix lift is fixed by the induced I, R, S actions")
    return g65, g64, g61, O, fix


# ---------------------------------------------------------------- Part B
def blk(S, x):
    return int(S[x, 2 * x]), int(S[x, 2 * x | 1]), int(S[x + 32, 2 * x]), int(S[x + 32, 2 * x | 1])


def part_b(g65, g64, fix):
    print("Part B — exact per-class values of raw, cond, lin on the 64 Fix lifts (768 classes)")
    SH, classes, rawopt, res = g64["SH"], g64["classes"], g65["rawopt"], g64["res"]
    T = {}
    for D in classes:
        S = SH[D]
        B = [blk(S, x) for x in range(32)]
        rv = {f: prod((a * d if not (f >> x) & 1 else b * c) for x, (a, b, c, d) in enumerate(B)) for f in fix}
        lv = {f: sum((a + d if not (f >> x) & 1 else b + c) for x, (a, b, c, d) in enumerate(B)) for f in fix}
        den = prod((a + b) * (c + d) for a, b, c, d in B)
        umax = prod(max(a * d, b * c) for a, b, c, d in B)
        mr = max(rv.values())
        ml = max(lv.values())
        T[D] = {
            "B": B, "den": den, "rv": rv, "lv": lv,
            "MR": mr, "argR": sorted(f for f in fix if rv[f] == mr),
            "ML": ml, "argL": sorted(f for f in fix if lv[f] == ml),
            "SR": sum(rv.values()),
            "UR": umax, "UL": sum(max(a + d, b + c) for a, b, c, d in B),
            "UargR": rawopt[D][1], "Uties": rawopt[D][2],
        }
        check(umax == rawopt[D][0], "unconstrained raw max = Q65 rawopt")
        check(Fr(umax, den) == res[D][0], "unconstrained cond max = Q64 res (cond = raw / prod (a+b)(c+d))")
    # cond on a Fix lift equals Q64's cond factor product: spot-check against Q64's own function on orbit reps
    cond = g64["cond"]
    for D in list(classes)[:24]:
        S = SH[D]
        for f in fix[:8]:
            check(prod((cond(S, x, (f >> x) & 1) for x in range(32)), start=Fr(1)) == Fr(T[D]["rv"][f], T[D]["den"]),
                  "Fix cond value = product of Q64 cond factors")
    print("  768 classes x 64 Fix lifts: raw, cond = raw/den, lin computed exactly; unconstrained maxima match Q64/Q65")
    return T


# ---------------------------------------------------------------- helpers
def q24_of(g64):
    ops8, clsof = g64["ops8"], g64["clsof"]
    return lambda D: frozenset(clsof(op(D)) for op in ops8)


def name_orbit(orb, O):
    for k, v in O.items():
        if orb == v:
            return k
    return "new:" + str(min(orb))


def winners_exact(score, classes):
    vals = sorted(set(score.values()), reverse=True)
    W = frozenset(D for D in classes if score[D] == vals[0])
    return W, vals[0], vals[1]


# ---------------------------------------------------------------- Part C
def part_c(g65, g64, O, T, fix):
    print("Part C — carry-over lemma: an unconstrained winner whose best lift is in Fix stays the Fix-first winner")
    classes = g64["classes"]
    fs = set(fix)
    out = {}
    # unconstrained MAP winners in the record: cond (orbit 1), raw (orbits 3, 5), lin (orbit 5)
    for name, U, M in (("cond", lambda D: Fr(T[D]["UR"], T[D]["den"]), lambda D: Fr(T[D]["MR"], T[D]["den"])),
                       ("raw", lambda D: T[D]["UR"], lambda D: T[D]["MR"]),
                       ("lin", lambda D: T[D]["UL"], lambda D: T[D]["ML"])):
        us = {D: U(D) for D in classes}
        ms = {D: M(D) for D in classes}
        check(all(ms[D] <= us[D] for D in classes), f"{name}: Fix-first score <= unconstrained score on every class")
        Wu, top, _ = winners_exact(us, classes)
        inF = frozenset(D for D in Wu if ms[D] == top)
        out[name] = (Wu, inF)
    return out


# ---------------------------------------------------------------- Part D
def part_d(g65, g64, g61, O, T, fix):
    print("Part D — CLASSIFICATION: Fix-first winner of every archived dictionary functional")
    classes, q24 = g64["classes"], q24_of(g64)
    exc = g61["exc"]
    rows = {}

    def record(name, score, exact=True):
        W, v0, v1 = winners_exact(score, classes)
        orbs = {q24(D) for D in W}
        check(all(o <= W for o in orbs), f"{name}: winner set is a union of Q24 orbits")
        labels = sorted(name_orbit(o, O) for o in orbs)
        lifts = sorted({tuple(T[D]["argR"]) for D in W}) if name not in ("lin",) else sorted({tuple(T[D]["argL"]) for D in W})
        rows[name] = {"W": W, "orbits": labels, "margin": Fr(v0) / Fr(v1) if exact else None, "top": v0, "second": v1, "lifts": lifts,
                      "exc": all(D in exc for D in W)}
        return rows[name]

    # MAP type, exact
    record("cond = L_1", {D: Fr(T[D]["MR"], T[D]["den"]) for D in classes})
    record("raw", {D: T[D]["MR"] for D in classes})
    record("lin", {D: T[D]["ML"] for D in classes})
    record("Fix-mode", {D: Fr(T[D]["MR"], T[D]["SR"]) for D in classes})
    # sum type, exact
    record("Z^Fix", {D: Fr(T[D]["SR"], T[D]["den"]) for D in classes})
    record("ev^Fix", {D: T[D]["SR"] for D in classes})
    # lift-free: P(one step admissible) (Q65 adm)
    record("adm (lift-free)", dict(g65["adm"]))

    # horizon family L_n, n = 1..30, exact: L_n^Fix(D) = MR(D) prod u_{n-1} / prod u_n
    Mi = g65["Mi"]
    u = {D: [1] * 64 for D in classes}
    hz = {}
    for n in range(1, 31):
        sc = {}
        for D in classes:
            un = [sum(w * u[D][k] for k, w in Mi[D][h]) for h in range(64)]
            sc[D] = T[D]["MR"] * Fr(prod(u[D]), prod(un))
            u[D] = un
        if n == 1:
            check(all(sc[D] == Fr(T[D]["MR"], T[D]["den"]) for D in classes), "L_1^Fix = cond^Fix exactly")
        W, v0, v1 = winners_exact(sc, classes)
        orbs = {q24(D) for D in W}
        check(len(orbs) == 1 and next(iter(orbs)) == W, f"L_{n}^Fix: maximum on exactly one Q24 orbit")
        hz[n] = (name_orbit(next(iter(orbs)), O), v0 / v1)
    rows["L_n"] = hz

    # Doob limit: MR(D) / lambda_D^64, Perron bounds from Q65 (Collatz-Wielandt, rigorous)
    lo, hi = g65["lo"], g65["hi"]
    approx = {D: log(T[D]["MR"]) - 64 * log(float(lo[D])) for D in classes}
    best = max(approx.values())
    cand = [D for D in classes if approx[D] > best - 1e-9]
    orbs = {q24(D) for D in cand}
    check(len(orbs) == 1 and next(iter(orbs)) == frozenset(cand), "Doob^Fix: float leader is one Q24 orbit")
    Wd = frozenset(cand)
    d0 = min(Wd)
    check(all(T[D]["MR"] == T[d0]["MR"] and lo[D] == lo[d0] and hi[D] == hi[d0] for D in Wd), "Doob^Fix score data constant on the leading orbit")
    ok = all(T[d0]["MR"] * lo[D] ** 64 > T[D]["MR"] * hi[d0] ** 64 for D in classes if D not in Wd)
    check(ok, "Doob^Fix: leading orbit strictly first, certified with outward Perron bounds")
    second = max(approx[D] for D in classes if D not in Wd)
    rows["Doob"] = {"W": Wd, "orbits": [name_orbit(Wd, O)], "log_margin": best - second,
                    "lifts": sorted({tuple(T[D]["argR"]) for D in Wd})}

    # uniform-marginal bridge: MR(D) / prod_x (sqrt(ad) + sqrt(bc))^2, integer square-root bounds as in Q65
    SC = 10 ** 12

    def sqb(N):
        r = isqrt(N * SC * SC)
        return Fr(r, SC), Fr(r + 1, SC)

    Blo, Bhi = {}, {}
    for D in classes:
        dl = dh = Fr(1)
        for a, b, c, d in T[D]["B"]:
            (p0, p1), (q0, q1) = sqb(a * d), sqb(b * c)
            dl *= (p0 + q0) ** 2
            dh *= (p1 + q1) ** 2
        Blo[D], Bhi[D] = T[D]["MR"] / dh, T[D]["MR"] / dl
    ap = {D: float(Blo[D]) for D in classes}
    top = max(ap.values())
    cand = frozenset(D for D in classes if ap[D] > top * (1 - 1e-9))
    orbs = {q24(D) for D in cand}
    check(len(orbs) == 1 and next(iter(orbs)) == cand, "bridge^Fix: float leader is one Q24 orbit")
    b0 = min(cand)
    check(all(Blo[b0] > Bhi[D] for D in classes if D not in cand), "bridge^Fix: leading orbit strictly first (certified bounds)")
    rows["bridge"] = {"W": cand, "orbits": [name_orbit(cand, O)], "margin_lo": Blo[b0] / max(Bhi[D] for D in classes if D not in cand),
                      "lifts": sorted({tuple(T[D]["argR"]) for D in cand})}
    return rows


# ---------------------------------------------------------------- Part E
EXPECT = {                       # functional: (winning orbits, Fix-first lift there, margin over runner-up (6 d.p.))
    "cond = L_1": (["1"], SIGMA1, 4.544516),
    "raw": (["3", "5"], SIGMA1, 31345665.6384),
    "lin": (["3", "5"], SIGMA1, 1.484211),
    "Fix-mode": (["5"], SIGMA1, 1.013787),
    "Z^Fix": (["1"], SIGMA1, 3.947),
    "ev^Fix": (["3"], SIGMA1, 1.179441),
    "adm (lift-free)": (["5"], None, 26.561657),
}


def part_e(g64, g61, O, T, rows, C):
    print("Part E — assertions: the Fix-first table, the carry-over sets, and the exceptional-pair theorem")
    exc, res = g61["exc"], g64["res"]
    # carry-over lemma inputs
    check(C["cond"][1] == O["1"] and C["raw"][1] == O["3"] | O["5"] and C["lin"][1] == frozenset(),
          "carry-over: best unconstrained lift in Fix on orbit 1 (cond), orbits 3+5 (raw), nowhere (lin, orbit 5)")
    for k, (orbs, lift, m) in EXPECT.items():
        r = rows[k]
        check(r["orbits"] == orbs, f"{k}: Fix-first winner orbits {r['orbits']} != {orbs}")
        check(round(float(r["margin"]), 6) == m, f"{k}: margin {float(r['margin']):.6f} != {m}")
        if lift is not None:
            check(r["lifts"] == [(lift,)], f"{k}: Fix-first lift on the winner")
    check((rows["lin"]["top"], rows["lin"]["second"]) == (564, 380), "lin^Fix: 564 on orbits 3 and 5 against 380")
    vals = sorted({r[0] for r in res.values()}, reverse=True)
    check(rows["cond = L_1"]["margin"] == vals[0] / vals[1], "cond^Fix margin = Q64's unconstrained margin (carry-over)")
    hz = rows["L_n"]
    want = {n: ("1" if n <= 2 else "3" if n <= 12 else "4") for n in range(1, 31)}
    check({n: v[0] for n, v in hz.items()} == want, "L_n^Fix: orbit 1 for n = 1, 2; orbit 3 for n = 3..12; orbit 4 for n = 13..30")
    check(rows["Doob"]["orbits"] == ["4"] and rows["Doob"]["lifts"] == [(SIGMA0,)], "Doob^Fix: orbit 4 with sigma_0")
    check(rows["bridge"]["orbits"] == ["1"] and rows["bridge"]["lifts"] == [(SIGMA1,)] and rows["bridge"]["margin_lo"] > 3,
          "bridge^Fix: orbit 1 with sigma_1, margin > 3")
    # theorem: every Fix-first winner is an exceptional orbit and its Fix-first lift is that orbit's C3 lift
    allW = [rows[k]["W"] for k in EXPECT] + [rows["Doob"]["W"], rows["bridge"]["W"]]
    allW += [O[v[0]] for v in hz.values()]
    check(all(D in exc for W in allW for D in W), "every Fix-first winner is exceptional (a C3 lift exists, Q61)")
    for k in list(EXPECT)[:-1] + ["Doob", "bridge"]:
        W = rows[k]["W"]
        key = "argL" if k == "lin" else "argR"
        check(all(T[D][key] == [exc[D][2]] for D in W), f"{k}: the Fix-first lift is the C3 lift of the winning class")
    for n, (lab, _) in hz.items():
        check(all(T[D]["argR"] == [exc[D][2]] for D in O[lab]), f"L_{n}^Fix: the Fix-first lift is the C3 lift")
    # orbit 4: exceptional with C3 lift sigma_0, which is also its unique unconstrained Lik lift (constraint not binding)
    check(all(exc[D][2] == SIGMA0 and T[D]["Uties"] == 0 and T[D]["UargR"] == SIGMA0 and T[D]["MR"] == T[D]["UR"] for D in O["4"]),
          "orbit 4: C3 lift sigma_0 = unique unconstrained Lik lift; Fix does not bind there")
    # orbit X loses exactly a factor 400 under Fix; it wins no Fix-first functional
    check(all(Fr(T[D]["MR"], T[D]["UR"]) == Fr(1, 400) for D in O["X"]), "orbit X: Fix-first raw = 1/400 of its unconstrained raw")
    check(not any(W & O["X"] for W in allW), "orbit X wins no Fix-first functional")
    # scope of the theorem: it is a fact about the winners, not a property of Fix on every class
    ex_ok = Counter(T[D]["argR"] == [exc[D][2]] for D in exc)
    bad = sorted({g64["orbit_of"][D] for D in exc if T[D]["argR"] != [exc[D][2]]})
    check(ex_ok == Counter({True: 40, False: 8}) and len(bad) == 1,
          "exceptional classes: Fix-max raw lift = C3 lift on 40 of 48; one exceptional orbit differs")
    nonex = Counter("s0" if T[D]["argR"] == [SIGMA0] else "s1" if T[D]["argR"] == [SIGMA1] else f"other/{len(T[D]['argR'])}"
                    for D in g64["classes"] if D not in exc)
    check(nonex == Counter({"other/1": 512, "other/2": 144, "s0": 32, "s1": 16, "other/4": 16}),
          "non-exceptional classes: Fix-max raw lift census")
    print(f"  scope: Fix-max raw lift = C3 lift on 40/48 exceptional classes (not on Q64 orbit {bad[0]}); "
          f"non-exceptional census {dict(nonex)}")
    # the dictionary is not picked: at least two distinct winners among functionals whose winners carry over unchanged
    check(rows["cond = L_1"]["orbits"] != [hz[3][0]] and C["cond"][1] and O["3"] <= C["raw"][1],
          "structural: cond (orbit 1) and L_3 (orbit 3) are both carried over, so Fix-first cannot unify them")
    distinct = {tuple(rows[k]["orbits"]) for k in EXPECT} | {(v[0],) for v in hz.values()} | {("4",), ("1",)}
    check(distinct == {("1",), ("3",), ("5",), ("3", "5"), ("4",)}, "Fix-first winners: orbits 1, 3, 5, the tie {3, 5}, and 4")


# ---------------------------------------------------------------- Part F
def part_f(g65, O):
    print("Part F — the new branch: orbit 4's coefficient fibre (c-fibre machinery, archived Q82 run unmodified)")
    spec = importlib.util.spec_from_file_location("s2_c_fibre", CFIBRE)
    cf = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cf)                      # defines functions only; its main() is not run
    cwd = os.getcwd()
    os.chdir(ROOT)
    t0 = time.time()
    try:
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                g82 = runpy.run_path(os.path.join(ROOT, Q82))
        except SystemExit as e:
            check(e.code in (0, None), f"Q82 archived certificate exited {e.code}")
            return None
    finally:
        os.chdir(cwd)
    print(f"  Q82 executed unmodified, its own checks passed ({time.time() - t0:.1f} s)")
    cf.EXPECT["4"] = EXPECT4
    sp = cf.part_c(g82, {"4": O["4"]})
    R = cf.part_d(g65, g82, {"4": O["4"]}, sp)["4"]
    check(cf.FAILS == [], f"c-fibre machinery on orbit 4: {cf.FAILS}")
    QS = cf.QS
    check(R["cgap"] is None and R["l4"] == QS(Fr(6, 5)), "orbit 4: Walsh-4 minimum 6/5 > 1, so gap(K_c) = c for every c > 0")
    lines = {k: (h, sl) for k, (h, sl) in R["lines"].items()}
    check(lines == {"P5": (16, QS(Fr(26, 15))), "P3+": (18, QS(Fr(31, 20))), "P3-": (18, QS(Fr(29, 20))), "dark": (16, QS(Fr(41, 30)))},
          "orbit 4 quartet poles: P5 16 + 26c/15, P3 18 + 31c/20 and 18 + 29c/20, dark 16 + 41c/30 (all rational)")
    got = [(c, {u, v}) for c, u, v in R["walls"]]
    check(got == [(QS(Fr(120, 17)), {"P5", "P3-"}), (QS(Fr(120, 11)), {"P5", "P3+"})],
          "orbit 4 collisions: P5 = P3- at c = 120/17, P5 = P3+ at c = 120/11 (source-carrying); no dark collision")
    check(R["devs"] == [0] and R["hit"] == 8, "orbit 4: source weights (4,2,2,0) on all 8 classes")
    eq = set(g82["eq"])
    census = {b: len(O[b] & eq) for b in ("1", "3", "4", "5", "X")}
    check(len(eq) == 272 and census == {"1": 8, "3": 0, "4": 8, "5": 0, "X": 0},
          "(4,2,2,0): Q82's 272 classes meet B^Fix = {1,3,4,5} in orbits 1 and 4 exactly; none on 3, 5, X")
    print(f"  (4,2,2,0) census on the branches (Q82's 272 classes): {census}")
    return R


# ---------------------------------------------------------------- main
def main() -> int:
    t0 = time.time()
    A = part_a()
    if A is None:
        print("\nFAILED: Part A")
        return 1
    g65, g64, g61, O, fix = A
    T = part_b(g65, g64, fix)
    C = part_c(g65, g64, O, T, fix)
    for k, (Wu, inF) in C.items():
        print(f"  {k}: unconstrained winners {sorted(name_orbit(o, O) for o in {q24_of(g64)(D) for D in Wu})}; "
              f"best unconstrained lift in Fix on {len(inF)} of them")
    rows = part_d(g65, g64, g61, O, T, fix)
    for k, r in rows.items():
        if k == "L_n":
            segs = [f"{n}:{lab}({float(m):.4f})" for n, (lab, m) in r.items()]
            print("  L_n^Fix winners (n: orbit (margin)): " + ", ".join(segs))
        elif k == "Doob":
            print(f"  Doob^Fix: orbit {r['orbits']}, log-margin {r['log_margin']:.6f}, lift {[[hex(f) for f in t] for t in r['lifts']]}")
        elif k == "bridge":
            print(f"  bridge^Fix: orbit {r['orbits']}, margin > {float(r['margin_lo']):.4f}, lift {[[hex(f) for f in t] for t in r['lifts']]}")
        else:
            lf = "" if k.startswith("adm") else f", lift {[[hex(f) for f in t] for t in r['lifts']]}"
            print(f"  {k}: orbit {r['orbits']}, margin {float(r['margin']):.6f}{lf}")
    part_e(g64, g61, O, T, rows, C)
    part_f(g65, O)
    print()
    print("SUMMARY  Symmetry first, then likelihood (lift restricted to the 64 <I,R,S>-fixed lifts), every archived")
    print("SUMMARY  dictionary functional, exact over all 768 A5 classes:")
    print("SUMMARY    orbit 1, sigma_1: Q64 cond = L_1, L_2, Bayes marginal Z^Fix, uniform-marginal bridge")
    print("SUMMARY    orbit 3, sigma_1: L_3 .. L_12, evidence ev^Fix (admissibility as data)")
    print("SUMMARY    orbit 5, sigma_1: Bayes conditional mode within Fix; P(admissible) (lift-free, unchanged)")
    print("SUMMARY    orbits 3 = 5 tie, sigma_1: raw likelihood; linear overlap (564 each)")
    print("SUMMARY    orbit 4, sigma_0: L_13 .. L_30 and the Doob limit (replaces the non-exceptional orbit X)")
    print("SUMMARY  OBSTRUCTION: Fix-first does not pick the dictionary. Carry-over lemma: where the unconstrained winner's")
    print("SUMMARY  best lift is already <I,R,S>-fixed (cond -> orbit 1, L_3 -> orbit 3) Fix-first keeps it, so the split stays.")
    print("SUMMARY  THEOREM: every Fix-first winner is an exceptional orbit carrying its own C3 lift (sigma_1 or sigma_0);")
    print("SUMMARY  orbit X (no C3 lift, 16 tied lifts) wins nothing once the lift is <I,R,S>-fixed.")
    print("SUMMARY  orbit 4 (the new branch): gap(K_c) = c for all c > 0; source-pole collisions at c = 120/17, 120/11;")
    print("SUMMARY  source weights (4,2,2,0) on all 8 classes. Under Fix-first, (4,2,2,0) holds on branches 1 and 4.")
    print(f"total {time.time() - t0:.1f} s")
    if FAILS:
        print(f"\nFAILED: {len(FAILS)} check(s)")
        return 1
    print("\nPASS (Fix-first dictionary selection classified as stated)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
