#!/usr/bin/env python3
"""s2.gate_a_conditioning_fibre_audit -- certificate (P2.2, the dictionary slot of M).  Exits non-zero on failure.

Background (`s2.gate_a_chronology_automorphisms`, Part D): D -> S_D (the engine's integer twirled chronology in history
coordinates, Q64's S_hist) takes 192 values on the 768 classes; its fibres are exactly {D, I.D, gamma.D, I.gamma.D},
the orbits of N/A5, N = the 240 signed axis permutations normalising the A5 code action, gamma outer on the axes.
A function on the 768 classes is a function of S_D  <=>  it is constant on these 192 fibres (they are its level sets).

Part A  AUDIT, all 768 classes (s2 RESUME Next 1 of 22:45).  The archived Q65 certificate is executed unmodified and its
        own per-class tables are read: Q64's conditioned likelihood L and its maximising lift; the raw likelihood and
        its lift; the horizon-n scores L_n, n = 1..30 (recomputed with Q65's own recursion from Q65's own M_D and raw
        optimum, and matched against Q65's recorded winners); the Doob data (M_D and raw; lambda_D is a function of
        M_D); the one-step Bayes tables Z_D, P_D, adm_D, ev_D; the bridge bounds; Q64's two unconditioned tables (lin,
        raw).  Every table is constant on all 192 fibres: every recorded conditioning reads D only through S_D.
Part B  STRUCTURE.  (1) The 16 self-paired Q24 orbits are the Q24 orbits that are unions of fibres; each of the other 80
        meets each of its fibres in exactly 2 classes and its partner in the other 2.  (2) Hence any fibre-constant
        functional whose maximiser is exactly one Q24 orbit selects a self-paired orbit: the record base B lies among
        the 16 by force, not by accident.  (3) Q24-invariance of each table, tested on all 96 orbits (reported as found).
Part C  The native objects that read D directly.  (1) The pulled-back frame total T_D (the 5 octahedral frames, as in
        `s2.gate_a_moduli_space`) is constant on fibres: N's axis image PGL(2,5) fixes the frame total, so FT and FT2
        are functions of S_D.  (2) The 40-word support of im U_h is preserved by all 240 elements of N, so supp_D and
        Q64's support test are fibre-constant; but every outer element maps the face count by 0<->5, 1<->4.
        (3) The carrier itself (engine `carrier_projectors`, exact rational): P8 = proj im U_h and its 4_3 part H3 are
        preserved by the inner half of N and by no outer element; the 4_5 part H5 by all 240.  So P8_D, H3_D (history
        coordinates) separate D from gamma.D on every class, and (S_D, P8_D) takes exactly 384 values.
        (4) The lift-carrier overlap Tr(P_s P8_D P_s^T P8_D), s = sigma_0, sigma_1, is nevertheless gamma-blind on all 768
        classes; for sigma_1 it is maximal (= 4) exactly on orbit 1 (recorded as data, not as a principle).

Exact throughout: integer matrices, Fractions, integer combinatorics.  No measured value, no fitted number; delta_star
and delta_cl do not enter.  --negative-control injects a table entry that reads D beyond S_D; the run must exit 1.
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
from itertools import combinations, permutations
from math import prod
from pathlib import Path

import numpy as np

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


def main() -> int:
    t0 = time.time()
    from cathedral_engine import histories as H

    C = H.a5_classes()
    S = H.twirled_chronologies()
    orbs = H.q24_orbits()
    orb_of = {D: i for i, o in enumerate(orbs) for D in o}
    check(len(C) == 768 and len(orbs) == 96, "768 proper-A5 classes, 96 Q24 orbits (engine)")

    # ------------------------------------------------------------------ the fibres of D -> S_D and the normaliser N
    key = {D: S[D].tobytes() for D in C}
    fb = {}
    for D in C:
        fb.setdefault(key[D], []).append(D)
    fibres = [frozenset(v) for v in fb.values()]
    fib_of = {D: f for f in fibres for D in f}
    check(len(fibres) == 192 and all(len(f) == 4 for f in fibres), "S_D takes 192 values on the 768 classes, each on exactly 4 (its fibres)")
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
    check(len(axis_img) == 60 and len(nrm_ax) == 120 and len(Nq) == 240,
          "N: 240 signed axis permutations normalise the A5 code action; axis parts = the 120 of PGL(2,5), 60 inner (A5)")
    act = lambda tau, t, D: tuple(2 * tau[x // 2] + ((x & 1) ^ ((t >> tau[x // 2]) & 1)) for x in D)
    check(all(frozenset(H.class_of(act(tau, t, D)) for tau, t, _ in Nq) == fib_of[D] for D in C),
          "every fibre of D -> S_D is exactly an N-orbit {D, I.D, gamma.D, I.gamma.D} (re-derived)")
    inner = [(tau, t, q) for tau, t, q in Nq if tau in axis_img]
    outer = [(tau, t, q) for tau, t, q in Nq if tau not in axis_img]
    check(len(inner) == 120 and len(outer) == 120, "N = inner half (A5 x <I>, 120) + outer half (axis part outside PSL(2,5), 120)")
    Icl = {D: H.class_of(tuple(x ^ 1 for x in D)) for D in C}
    tau_g, t_g, _ = outer[0]
    gam = {D: H.class_of(act(tau_g, t_g, D)) for D in C}
    check(all(fib_of[D] == frozenset({D, Icl[D], gam[D], Icl[gam[D]]}) and len({D, Icl[D], gam[D], Icl[gam[D]]}) == 4 for D in C),
          "with one outer element gamma: fibre(D) = {D, I.D, gamma.D, I.gamma.D}, four distinct classes, on all 768")

    # ------------------------------------------------------------------ Part A: the Q65 audit
    print("Part A: every recorded Q64/Q65 conditioning table is constant on the 192 fibres (reads D only through S_D)")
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
    SH, cls65, g64 = g65["SH"], g65["classes"], g65["G"]
    check(set(cls65) == set(C) and all(np.array_equal(np.asarray(SH[D]), S[D]) for D in C),
          "Q64/Q65's S_hist equals the engine's S_D on all 768 classes (same representatives)")
    O = {"1": frozenset(g65["O1"]), "3": frozenset(g65["O3"]), "5": frozenset(g65["O5"]), "X": frozenset(g65["X"])}
    check(all(len(v) == 8 and v in set(orbs) for v in O.values()), "Q65's base B = {1, 3, 5, X}: four Q24 orbits of 8 classes")

    Mi, rawopt = g65["Mi"], g65["rawopt"]
    tables = {
        "Q64 conditioned likelihood L (value, lift, ties)": {D: tuple(g64["res"][D]) for D in C},
        "Q65 raw optimum (value, lift, ties)": {D: tuple(rawopt[D]) for D in C},
        "Q65 M_D = S_D on the URT graph (Doob input; lambda_D is its Perron root)": {D: tuple(map(tuple, Mi[D])) for D in C},
        "Q65 one-step Bayes marginal Z_D": dict(g65["Z"]),
        "Q65 posterior mode P_D": dict(g65["P"]),
        "Q65 admissibility adm_D": dict(g65["adm"]),
        "Q65 admissibility-as-evidence ev_D": dict(g65["ev"]),
        "Q65 uniform-marginal bridge bounds (lo, hi)": {D: (g65["Blo"][D], g65["Bhi"][D]) for D in C},
        "Q64 unconditioned linear overlap (value, lift, ties)": {D: tuple(g64["rl"][D]) for D in C},
        "Q64 unconditioned raw likelihood (value, lift, ties)": {D: tuple(g64["rr"][D]) for D in C},
    }
    if NEG:   # a 'conditioning' that reads D beyond S_D: it must be caught
        D0 = min(fibres[0])
        tables["Q65 admissibility adm_D"][D0] += 1
    const = lambda T: all(len({T[D] for D in f}) == 1 for f in fibres)
    for name, T in tables.items():
        check(len(T) == 768 and const(T), f"{name}: constant on all 192 fibres")

    # the horizon-n scores, n = 1..30, recomputed with Q65's own recursion from Q65's own M_D and raw optimum
    t2 = time.time()
    u = {D: [1] * 64 for D in C}
    horizon_const, horizon_win = True, True
    sc_by_n = {}
    for n in range(1, 31):
        sc = {}
        for D in C:
            un = [sum(w * u[D][k] for k, w in Mi[D][h]) for h in range(64)]
            sc[D] = rawopt[D][0] * Fr(prod(u[D]), prod(un))
            u[D] = un
        horizon_const &= const(sc)
        top = max(sc.values())
        horizon_win &= frozenset(D for D in C if sc[D] == top) == g65["winners"][n][0]
        if n in (1, 2, 3, 11, 12, 30):
            sc_by_n[n] = sc
    print(f"     horizon scores n = 1..30 on 768 classes recomputed ({time.time() - t2:.1f} s)")
    check(all(sc_by_n[1][D] == g64["res"][D][0] for D in C), "horizon 1 reproduces Q64's L exactly (as in Q65)")
    check(horizon_win, "the recomputed horizon maximisers equal Q65's recorded winners for every n = 1..30")
    check(horizon_const, "every horizon-n score L_n (n = 1..30) is constant on all 192 fibres")
    check(all(g65["u"][D] == u[D] for D in C), "the recomputed u_30 equals Q65's own u_30 on every class")
    print("     so all ten recorded objective families (L = L_1, L_n for n <= 30, Doob L_inf = raw/lambda^64, Z, P, adm, ev,")
    print("     bridge B, lin, raw) are functions of S_D, and every selection they make is a union of fibres.")

    # ------------------------------------------------------------------ Part B: structure
    print("Part B: self-paired orbits; a single-orbit maximiser of a fibre-constant functional is self-paired")
    selfp = [i for i, o in enumerate(orbs) if all(fib_of[D] <= o for D in o)]
    check(len(selfp) == 16 and all(sum(1 for f in fibres if f <= orbs[i]) == 2 for i in selfp),
          "exactly 16 Q24 orbits are unions of fibres (two fibres each)")
    partner = {}
    ok = True
    for i, o in enumerate(orbs):
        if i in selfp:
            continue
        mates = set()
        for D in o:
            f = fib_of[D]
            ok &= len(f & o) == 2
            mates |= {orb_of[x] for x in f - o}
        ok &= len(mates) == 1
        partner[i] = next(iter(mates))
    check(ok and all(partner[partner[i]] == i and partner[i] != i for i in partner) and len(partner) == 80,
          "each of the other 80 orbits meets each of its fibres in exactly 2 classes, the other 2 in one partner orbit (40 pairs)")
    check(all(not all(fib_of[D] <= orbs[i] for D in orbs[i]) for i in partner),
          "so none of the 80 is a union of fibres: a fibre-constant functional cannot single one out from its partner")
    base = {b: orbs.index(O[b]) for b in O}
    check(all(i in selfp for i in base.values()),
          "COROLLARY: Q65's four single-orbit maximisers (B = 1, 3, 5, X) are self-paired, as they must be (Part A + B1)")
    # the other recorded maximisers
    W64 = frozenset(D for D in C if g64["res"][D][0] == max(g64["res"][x][0] for x in C))
    Wl = frozenset(g64["Wl"])
    Wr = frozenset(g64["Wr"])
    unions = lambda Sx: {orb_of[D] for D in Sx}
    check(W64 == O["1"] and len(Wl) == 8 and unions(Wl) == {base["5"]} and len(Wr) == 16 and unions(Wr) == {base["3"], base["5"]},
          "Q64's maximisers: L -> orbit 1; lin -> orbit 5 (8 classes); raw -> orbits 3 and 5 (16 classes, a tie of two self-paired orbits)")
    # (3) Q24 invariance of each value table, as found (values only: a lift is a coordinate object and moves with R, S)
    val = lambda T: {D: (T[D][0] if isinstance(T[D], tuple) and len(T[D]) == 3 else T[D]) for D in C}
    vt = {nm: val(T) for nm, T in tables.items() if not nm.startswith("Q65 M_D")}
    for n in (1, 2, 3, 11, 12, 30):
        vt[f"horizon L_{n}"] = sc_by_n[n]
    q24inv = {nm: all(len({T[D] for D in o}) == 1 for o in orbs) for nm, T in vt.items()}
    print("     Q24-invariance of the values (constant on all 96 orbits):")
    for nm, v in q24inv.items():
        print(f"       {'yes' if v else 'no '}  {nm}")
    INV = {nm for nm, v in q24inv.items() if v}
    NOTINV = set(vt) - INV
    check(INV == {"Q65 raw optimum (value, lift, ties)", "Q65 posterior mode P_D", "Q65 admissibility-as-evidence ev_D",
                  "Q65 uniform-marginal bridge bounds (lo, hi)", "Q64 unconditioned linear overlap (value, lift, ties)",
                  "Q64 unconditioned raw likelihood (value, lift, ties)"}
          and NOTINV == {"Q64 conditioned likelihood L (value, lift, ties)", "Q65 one-step Bayes marginal Z_D",
                         "Q65 admissibility adm_D"} | {f"horizon L_{n}" for n in (1, 2, 3, 11, 12, 30)},
          "Q24-invariant value tables: raw, P_D, ev_D, the bridge, lin (six); NOT invariant: Q64's L, Z_D, adm_D and every "
          "horizon L_n tested (their maximisers are whole Q24 orbits all the same, as Q64/Q65 check)")
    blocks = len(selfp) + len(partner) // 2
    check(blocks == 56, "the quotient of the 768 classes by fibres and Q24 has 56 blocks: 16 self-paired orbits + 40 pairs")

    # ------------------------------------------------------------------ Part C: native objects that read D directly
    print("Part C: the frames, the U_h support and the 4_5 carrier are blind to gamma; im U_h and its 4_3 part are not")
    # (1) frames.  The 5 orthogonal frames of two-fold axes are a synthematic total of the 6 axes (s2.gate_a_moduli_space
    # builds it from coordinates).  Here it is characterised combinatorially: A5, transitive on the 6 axes, fixes exactly
    # one of the 6 totals; that total is the frame total (same T0 and same FT, FT2 counts as the moduli-space result).
    duads = [frozenset(d) for d in combinations(range(6), 2)]
    synth = [frozenset(s) for s in combinations(duads, 3) if len(set().union(*s)) == 6]
    totals = [frozenset(t) for t in combinations(synth, 5) if len(set().union(*t)) == 15]
    check(len(synth) == 15 and len(totals) == 6, "6 axes: 15 synthemes, 6 synthematic totals")
    mapT = lambda tau, T: frozenset(frozenset(frozenset(tau[x] for x in d) for d in s) for s in T)
    fixedA5 = [T for T in totals if all(mapT(tau, T) == T for tau in axis_img)]
    check(len(fixedA5) == 1, "exactly one synthematic total is fixed by the 60 axis images of A5: the frame total")
    TOTAL = fixedA5[0]
    check(all(mapT(tau, TOTAL) == TOTAL for tau in nrm_ax), "the frame total is fixed by all 120 of PGL(2,5), the outer half included")

    def pulled(D):
        inv = {D[j] // 2: j for j in range(6)}
        return frozenset(frozenset(frozenset(inv[x] for x in d) for d in s) for s in TOTAL)

    TD = {D: pulled(D) for D in C}
    check(const(TD), "the pulled-back frame total T_D is constant on all 192 fibres: the frames cannot tell D from gamma.D")
    rho = lambda T: frozenset(frozenset(frozenset((x + 1) % 6 for x in d) for d in s) for s in T)
    T0 = [T for T in totals if rho(T) == T]
    FT = frozenset(D for D in C if TD[D] == T0[0])
    FT2 = frozenset(D for D in C if rho(rho(TD[D])) == TD[D])
    check(len(T0) == 1 and len(FT) == 128 and len(FT2) == 384 and O["1"] <= FT,
          "FT (T_D = T0, 128 classes) and FT2 (384) as in s2.gate_a_moduli_space; both are unions of fibres")
    ft_orbs = {orb_of[D] for D in FT}
    print(f"     FT orbits (16): {sorted(ft_orbs)}; self-paired among them: {sorted(set(selfp) & ft_orbs)}")

    # (2) the hidden carrier's support and its face grading
    supp = H.uh_support()
    M = H.M_matrix()
    fc = [sum(r) for r in M]
    check(len(supp) == 40 and Counter(fc) == Counter({0: 12, 1: 20, 4: 20, 5: 12}) and supp == {c for c in range(N) if fc[c] in (1, 4)},
          "supp im U_h = the 40 words with exactly 1 or 4 faces (face-count profile 0:12, 1:20, 4:20, 5:12)")
    check(all(frozenset(q[c] for c in supp) == supp for tau, t, q in Nq),
          "ALL 240 elements of N preserve supp, the outer half included: supp_D and Q64's support test are fibre-constant")
    grade_inner = all(all(fc[q[c]] == fc[c] for c in range(N)) for tau, t, q in inner)
    grade_outer = all(all({0: 5, 1: 4, 4: 1, 5: 0}[fc[c]] == fc[q[c]] for c in range(N)) for tau, t, q in outer)
    check(grade_inner and grade_outer,
          "but the face grading is odd: the inner half preserves the face count, EVERY outer element maps it by 0<->5, 1<->4 "
          "(the 20 one-face words onto the 20 four-face words)")
    idx = {D: H.dictionary_index(D) for D in C}
    suppD = {D: frozenset(h for h in range(N) if idx[D][h] in supp) for D in C}
    check(const(suppD), "so supp_D (40 histories) is constant on all 192 fibres")

    # (3) the hidden carrier itself: P8 = proj im U_h, H3 / H5 its 4_3 / 4_5 parts (engine, exact rational, code coords)
    CP = H.carrier_projectors()
    conj_eq = lambda A, q: all(A[q[a]][q[b]] == A[a][b] for a in range(N) for b in range(N))
    prof = {nm: Counter((tau in axis_img, conj_eq(CP[nm], q)) for tau, t, q in Nq) for nm in ("P8", "H3", "H5")}
    print(f"     (inner?, preserved?) counts: {prof}")
    check(prof["P8"] == Counter({(True, True): 120, (False, False): 120}) and prof["H3"] == prof["P8"],
          "P8 = proj im U_h and its 4_3 part H3 are preserved by the inner half (A5 x <I>) and by NO outer element")
    check(prof["H5"] == Counter({(True, True): 120, (False, True): 120}), "its 4_5 part H5 is preserved by all 240 elements of N")
    den = 1
    for nm in ("P8", "H3", "H5"):
        for row in CP[nm]:
            for x in row:
                den = den * x.denominator // __import__("math").gcd(den, x.denominator)
    Pint = {nm: np.array([[int(x * den) for x in row] for row in CP[nm]], dtype=np.int64) for nm in ("P8", "H3", "H5")}
    pull = lambda nm, D: Pint[nm][np.ix_(list(idx[D]), list(idx[D]))]
    PD = {nm: {D: pull(nm, D).tobytes() for D in C} for nm in ("P8", "H3", "H5")}
    check(const(PD["H5"]), "in history coordinates H5_D is constant on all 192 fibres (the 4_5 carrier is blind to gamma)")
    check(all(PD[nm][Icl[D]] == PD[nm][D] and PD[nm][gam[D]] != PD[nm][D] for nm in ("P8", "H3") for D in C),
          "P8_D and H3_D are equal on D, I.D and DIFFER between D and gamma.D on every one of the 768 classes")
    check(len({(key[D], PD["P8"][D]) for D in C}) == 384 and len(set(PD["P8"][D] for D in C)) == 384,
          "(S_D, P8_D), and P8_D alone, take exactly 384 values, each on {D, I.D}: the hidden carrier halves every fibre")

    # (4) does the carrier see the lifts differently on the two fibre halves?  overlap Tr(P_s P8_D P_s^T P8_D) / den^2
    sig0, sig1 = H.sigma_lift(H.SIGMA0_BETA), H.sigma_lift(H.SIGMA1_BETA)
    keep = {nm: frozenset(D for D in C if frozenset(s[h] for h in suppD[D]) == suppD[D]) for nm, s in (("sigma_0", sig0), ("sigma_1", sig1))}
    for nm, K in keep.items():
        print(f"     {nm} maps supp_D to itself on {len(K)} classes, Q24 orbits {sorted({orb_of[D] for D in K})}")
    K1 = keep["sigma_1"]
    check(K1 == O["1"] and not keep["sigma_0"] and set(D for D in K1 if D in set(g64["exc"])) == set(O["1"]),
          "Q64's corroboration on all 768 classes: sigma_1 keeps supp_D exactly on orbit 1, sigma_0 nowhere; among Q61's exceptional "
          "classes exactly on orbit 1 (re-derived); being fibre-constant, it cannot see the outer class")
    ov = {}
    for nm, s in (("sigma_0", sig0), ("sigma_1", sig1)):
        sl = list(s)
        for D in C:
            A = pull("P8", D)
            ov[(nm, D)] = Fr(int(np.trace(A[np.ix_(sl, sl)] @ A)), den * den)
    for nm in ("sigma_0", "sigma_1"):
        diffB = {b: sorted({str(ov[(nm, D)]) for D in O[b]}) for b in "135X"}
        sep = sum(1 for D in C if ov[(nm, D)] != ov[(nm, gam[D])])
        print(f"     lift-carrier overlap Tr(P_s P8_D P_s^T P8_D) for {nm}: differs between D and gamma.D on {sep} classes; "
              f"values on B: {diffB}")
    sepB1 = [b for b in "135X" if any(ov[("sigma_1", D)] != ov[("sigma_1", gam[D])] for D in O[b])]
    print(f"     base orbits on which the sigma_1 overlap separates D from gamma.D: {sepB1}")
    check(all(ov[(nm, D)] == ov[(nm, gam[D])] for nm in ("sigma_0", "sigma_1") for D in C),
          "yet the lift-carrier overlap Tr(P_s P8_D P_s^T P8_D) is EQUAL on D and gamma.D for s = sigma_0, sigma_1 on all 768 "
          "classes: this functional of the carrier is gamma-blind")
    for nm in ("sigma_0", "sigma_1"):
        top = max(ov[(nm, D)] for D in C)
        arg = sorted({orb_of[D] for D in C if ov[(nm, D)] == top})
        print(f"     max overlap for {nm}: {top} on Q24 orbits {arg} ({sum(1 for D in C if ov[(nm, D)] == top)} classes)")
    top1 = max(ov[("sigma_1", D)] for D in C)
    check(top1 == 4 and frozenset(D for D in C if ov[("sigma_1", D)] == top1) == O["1"],
          "data, not a principle: the sigma_1 overlap is maximal (= 4, half of Tr P8 = 8) exactly on the 8 classes of orbit 1")
    isym = {nm: all(ov[(nm, Icl[D])] == ov[(nm, D)] for D in C) for nm in ("sigma_0", "sigma_1")}
    print(f"     overlap equal on D and I.D for every class: {isym} (reported, not a check)")

    print(f"\ns2.gate_a_conditioning_fibre_audit: all {NCHK} checks passed in {time.time() - t0:.1f} s")
    print("CLASSIFICATION: every recorded Q64/Q65 conditioning is a function of S_D, so it sees the 768 classes only through")
    print("  192 fibres; a single-orbit maximiser of such a functional must be one of the 16 self-paired Q24 orbits (B is, by force).")
    print("  The frame total, the U_h support and the 4_5 carrier are blind to the outer class gamma; the hidden carrier")
    print("  im U_h is not: its 4_3 part H3 separates D from gamma.D on every class, so (S_D, P8_D) has 384 values.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
