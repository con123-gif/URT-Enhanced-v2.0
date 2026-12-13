#!/usr/bin/env python3
"""Certificate for s2.gate_a_moduli_space (P2.2, Gate A acceptance (b), consolidated).

It proves, exactly, the parts of the moduli-space CLASSIFICATION that this result executes itself, and it audits that
every slot of M rests only on established team results, on the agreed clauses of partially reviewed ones, on archived
certificates re-executed inside the established P2.1 ledger, or on checks executed here. Pending team results may
appear only as context.

  Part E  fold of the established P2.1 ledger (ledger.toml): 39 rows, 80 cells, no unconditional selection; every one
          of the 8 ledger data is mapped to a factor of M or to a function on M; the joint selections couple exactly
          {dictionary, lift, chronology}.
  Part G  grade audit against STATE.md: proof supports are established / partial-agreed / record / here only.
  Part B  the base slot on all 768 proper-A5 classes: the pulled-back synthematic total T_D, rebuilt from the
          icosahedron's coordinates; exactly one total is fixed by the digit rotation (T0); FT := (T_D = T0) holds on
          exactly 128 classes = 16 of the 96 Q24 orbits; inside the recorded base B = {1, 3, 5, X} (archived Q65
          executed unmodified) FT holds on orbit 1 only.
  Part L  the lift slot: the URT predecessor blocks {x, x+32} (32 blocks), so 2^32 lifts; sigma_0, sigma_1 are lifts.
  Part N  the time-generator slot: the real logarithms of M = (pi/e) R(theta) are exactly L_n, n in Z (re-derived);
          minimal Frobenius norm gives n = 0 only.
  Part T  the transport slot: a real-linear T y = A y + B conj(y) is clock-gauge covariant iff B = 0 (re-derived).
  Part M  the clock-mode slot: the 24 native modes psi_m = 2 theta - 2 pi m/24 are pairwise distinct mod 2 pi and
          none is 0 mod 2 pi, so the golden-holonomy exclusion removes none of them.
  Part P  the slot table: 9 slots, each with moduli, proof grade, the recorded cuts and the minimal postulate.

Run from this folder. `--negative-control` cites a pending result as a proof support; the grade audit must fail (exit 1).
"""
from __future__ import annotations

import contextlib
import io
import os
import re
import runpy
import sys
import time
import tomllib
from collections import Counter
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))

NEG = "--negative-control" in sys.argv
T_START = time.time()
N_CHECKS = 0


def check(cond, msg):
    global N_CHECKS
    if not cond:
        print(f"FAIL: {msg}")
        raise SystemExit(1)
    N_CHECKS += 1
    print(f"  ok  {msg}")


TEAM = ROOT / "claude_team"
RES = TEAM / "results"
LEDGER = RES / "2026-12-04_s2_gate_a_ledger" / "ledger.toml"
Q65 = "research_archive/2026-11-13_q65_horizon_conditioned_selection/Q65_HORIZON_SELECTION_CERTIFICATE.py"

# ------------------------------------------------------------------------------------------------ slot table
# grade tags:  E = established (STATE.md Established), P = agreed clause of a partially reviewed result (STATE.md),
#              R = archived certificate re-executed by the established P2.1 ledger (row cited),
#              H = executed in this certificate.  Context ids (pending team results) are never proof supports.
SLOTS = [
    dict(slot="D", name="dictionary class (base slot)",
         moduli="768 proper-A5 classes = 96 Q24 orbits; each recorded conditioning premise selects one orbit of "
                "B = {1, 3, 5, X}",
         proof=["E:s2.gate_a_ledger", "R:Q11-Q12", "R:Q64", "R:Q65", "H:B"],
         cut="one conditioning premise (one-step likelihood or uniform bridge -> 1; n-step, n = 3..11 -> 3; "
             "admissibility as data -> 5; n >= 12 or Doob -> X); FT cuts B to orbit 1 but leaves 16 of 96 orbits "
             "on its own, and FT is itself a postulate (no native symmetry tested supplies it)",
         cut_proof=["E:s2.gate_a_ledger", "H:B", "P:s2.gate_a_ft_native_six_cycle"],
         context=["s2.gate_a_frame_rule", "s2.gate_a_base_slot_obstruction", "s2.gate_a_fix_first_dictionary"]),
    dict(slot="sigma", name="lift over the dictionary",
         moduli="2^32 URT lifts; every recorded selection is sigma_1 (jointly with D); 16 tied lifts over X; "
                "0 A5-invariant lifts among the 64 <I,R,S>-fixed ones",
         proof=["E:s2.gate_a_ledger", "R:Q61", "R:Q65", "R:Q127", "H:L"],
         cut="the same premise that cuts D (joint likelihood), except over X where no recorded single principle "
             "breaks the 16-way tie",
         cut_proof=["E:s2.gate_a_ledger", "R:Q65"],
         context=["s2.gate_a_lift_fibre", "s2.gate_a_lift_criterion"]),
    dict(slot="c", name="chronology coefficient c in K_c = H + c Abar_D",
         moduli="(0, inf) on every base orbit; a spectral principle sees c only through finitely many affine lines",
         proof=["P:s2.gate_a_c_obstruction", "E:s2.gate_a_ledger"],
         cut="a postulate naming one crossing value (36, 36, 27, 39 candidates on orbits 1, 3, 5, X), or a number "
             "from outside Gate A (P1's gauge-invariant pole); monotone and single-ratio principles select nothing",
         cut_proof=["P:s2.gate_a_c_obstruction"],
         context=["s2.gate_a_c_fibre", "s2.gate_a_c_structure", "s2.gate_a_dark_line_types",
                  "s2.gate_a_sigma_principles", "s2.gate_a_soft_lines_hecke"]),
    dict(slot="T", name="transport in y_{t+1} - e^{2i theta} T y_t",
         moduli="End_C(C^64) (covariant real-linear transports); unitary URT transports U(2)^32",
         proof=["H:T", "R:Q104", "R:Q127", "E:s2.gate_a_ledger"],
         cut="a named transport postulate (T = I; T = Q; T = P_sigma; T = T_H); the record selects none",
         cut_proof=["E:s2.gate_a_ledger", "R:Q104"],
         context=["s2.gate_a_independence", "s2.gate_a_static_mode_orbits", "s2.gate_a_source_direction_range"]),
    dict(slot="m", name="24-clock mode (phase)",
         moduli="Z/24: 24 distinct modes psi_m, none excluded by the golden holonomy",
         proof=["H:M", "R:Q92", "E:s2.gate_a_ledger"],
         cut="Q57's fixed-norm minimum gives m = 9, conditional on the unit-norm (scale) premise",
         cut_proof=["R:Q57", "E:s2.gate_a_ledger"],
         context=["s2.gate_a_symmetry_sweep"]),
    dict(slot="n", name="branch of the time generator",
         moduli="Z: the real logarithms L_n = (ln pi - 1) I + (2 pi/phi^2 + 2 pi n) J",
         proof=["H:N", "R:Q59"],
         cut="minimal Frobenius norm (principal branch) -> n = 0 uniquely",
         cut_proof=["H:N"],
         context=["s2.gate_a_independence"]),
    dict(slot="R", name="time reading of the clock direction",
         moduli=">= 2 points (Euclidean time vs Hamiltonian flow), a lower bound, not a classification",
         proof=["R:Q59", "E:s2.gate_a_ledger"],
         cut="reflection positivity / Wick rotation -> A; the complex structure -> B",
         cut_proof=["R:Q59"],
         context=["s2.gate_a_independence"]),
    dict(slot="a", name="contact scale of the Q119 Hamiltonian",
         moduli="(0, inf): the 60 minimisers are scale-blind, the gap is a(sqrt5 - 1)",
         proof=["R:Q119", "E:s2.gate_a_ledger"],
         cut="unit contact gap -> a = phi/2 (a normalisation postulate)",
         cut_proof=["R:Q119"],
         context=["s2.gate_a_independence"]),
    dict(slot="dt", name="step of the Q126 heat-bath instrument",
         moduli="every 0 < dt <= 1/13 valid (record); exact fibre (0, 1/r_max] pending",
         proof=["R:Q126", "E:s2.gate_a_ledger"],
         cut="a normalisation postulate (largest stochastic step, or the archived dt = 1/13 as a declaration)",
         cut_proof=["R:Q126"],
         context=["s2.gate_a_independence"]),
]

DATUM_TO_SLOT = {
    "dictionary": "D", "lift": "sigma", "coefficient_c": "c", "transport": "T", "clock": "m",
    "time_generator": ("n", "R", "a", "dt"),
    "chronology": "function of (D, sigma, c) in the K_c construction (K_c = H + c Abar_D); in Q68's bridge "
                  "construction the Q2-supported doubly stochastic kernels form [0,1]^32, cut to B_D (a function "
                  "of D) by Q72's joint premise (time reversal, bridge)",
    "source_weights": "function of D: (4,2,2,0) on orbit 1 only",
}

if NEG:
    SLOTS[1]["proof"].append("E:s2.gate_a_lift_fibre")   # a pending result smuggled in as a proof support


def main() -> int:
    # ---------------------------------------------------------------------------------------------- Part E
    print("Part E: fold of the established P2.1 ledger")
    L = tomllib.load(open(LEDGER, "rb"))
    rows = L["row"]
    cells = [(r, c) for r in rows for c in r["cells"]]
    check(len(rows) == 39 and len(cells) == 80, "ledger: 39 rows, 80 cells")
    cnt = Counter(c["verdict"] for _, c in cells)
    check(cnt["selects"] == 0, "no cell selects any datum unconditionally (P2.1, established)")
    data = set(L["meta"]["data"])
    check(data == set(DATUM_TO_SLOT), f"every ledger datum is mapped to a slot or a function on M: {sorted(data)}")
    slots = {s["slot"] for s in SLOTS}
    for d, v in DATUM_TO_SLOT.items():
        if isinstance(v, tuple):
            check(set(v) <= slots, f"datum {d} -> slots {v}")
        elif v in slots:
            check(True, f"datum {d} -> slot {v}")
        else:
            check(v.startswith("function of"), f"datum {d} -> {v}")
    sel = {}
    for r, c in cells:
        if c["verdict"] == "selects_conditional":
            sel.setdefault(c["datum"], set()).add(c["value"])
    check(sel["lift"] == {"sigma1"}, "every conditional lift selection is sigma_1")
    check({"orbit 1", "orbit 3", "orbit 5", "orbit X (non-exceptional)"} <= sel["dictionary"],
          "the dictionary gets the four incompatible conditional values 1, 3, 5, X")
    check(sel["source_weights"] == {"(4,2,2,0)"} and sel["clock"] == {"winding m=9"},
          "source weights (4,2,2,0) and clock winding m = 9 are the only other conditional selections")
    check(set(sel) == {"dictionary", "lift", "chronology", "source_weights", "clock"},
          "c, the transport and the time generator are never selected, even conditionally")
    # joint selections: data selected or narrowed in one row under one premise set
    coupled = set()
    for r in rows:
        by_prem = {}
        for c in r["cells"]:
            if c["verdict"] in ("selects_conditional", "narrows"):
                by_prem.setdefault(tuple(sorted(c["premises"])), set()).add(c["datum"])
        for ds in by_prem.values():
            if len(ds) > 1:
                coupled |= ds
    check(coupled == {"dictionary", "lift", "chronology"},
          f"the only jointly selected data are {sorted(coupled)} (one coupled block of M)")
    q68 = [c for r, c in cells if r["id"] == "Q68" and c["datum"] == "chronology" and c["premises"] == ["bridge"]]
    q72 = [c for r, c in cells if r["id"] == "Q72" and c["datum"] == "chronology"]
    check(len(q68) == 1 and q68[0]["verdict"] == "free" and "32 independent blocks" in q68[0]["note"]
          and len(q72) == 1 and q72[0]["value"] == "bridge B_D"
          and sorted(q72[0]["premises"]) == ["bridge", "time_reversal"],
          "bridge construction: [0,1]^32 free (Q68), cut to B_D only by (time reversal, bridge) jointly (Q72)")
    q57 = [c for r, c in cells if r["id"] == "Q57" and c["datum"] == "clock"]
    check(len(q57) == 1 and sorted(q57[0]["premises"]) == ["energy", "scale"],
          "the m = 9 selection (Q57) needs the energy and scale premises jointly")

    # ---------------------------------------------------------------------------------------------- Part G
    print("Part G: grade audit (proof supports must be established, partial-agreed, record or executed here)")
    state = (TEAM / "STATE.md").read_text()
    est_sec = state.split("## Established")[1].split("## Obstructions")[0]
    par_sec = state.split("## Disputed or partial")[1].split("## Dead ends")[0]
    tick = re.compile(r"`([a-z0-9]+\.[a-z0-9_]+)`")
    est = {m for line in est_sec.splitlines() if line.startswith("| 20") for m in tick.findall(line.split("|")[2])}
    par = {m for line in par_sec.splitlines() if line.startswith("| 20") for m in tick.findall(line.split("|")[2])}
    check("s2.gate_a_ledger" in est, "STATE.md lists s2.gate_a_ledger as established")
    # P-graded supports: agreed clauses of a partial review, or the whole result once promoted (a promotion is fine)
    check({"s2.gate_a_c_obstruction", "s2.gate_a_ft_native_six_cycle"} <= par | est,
          "STATE.md lists the c obstruction and the FT six-cycle test as partial (nothing disputed) or established")
    clauses = {"s2.gate_a_c_obstruction": ("Lemma 1", "Classification 3", "Theorem 2", "nothing disputed"),
               "s2.gate_a_ft_native_six_cycle": ("all 14400 600-cell isometries act on the six axes by exactly A",
                                                 "nothing disputed")}
    for rid, keys in clauses.items():
        if rid in est:
            check(True, f"{rid} is established: every clause used is agreed")
        else:
            row = next(l for l in par_sec.splitlines() if rid in l)
            check(all(k in row for k in keys), f"{rid}: the clauses used here are among the agreed ones")
    check("Corollary 4" not in " ".join(s["cut"] for s in SLOTS), "the unreviewed Corollary 4 of the c obstruction is not used")
    ledger_ids = {r["id"] for r in rows}
    ledger_q = {q for r in rows for q in r["qnums"]}
    here = {"B", "L", "N", "T", "M"}
    pending_seen = set()
    for s in SLOTS:
        for tag in s["proof"] + s["cut_proof"]:
            kind, ref = tag.split(":", 1)
            if kind == "E":
                ok = ref in est
            elif kind == "P":
                ok = ref in par or ref in est
            elif kind == "H":
                ok = ref in here
            elif kind == "R":
                num = int(re.match(r"Q(\d+)", ref).group(1))
                row = [r for r in rows if r["id"] == ref or num in r["qnums"]]
                ok = bool(row) and all(r["checks"] for r in row)
            else:
                ok = False
            check(ok, f"slot {s['slot']}: proof support {tag} has grade {kind}")
        used = {t.split(":", 1)[1] for t in s["proof"] + s["cut_proof"]}
        for ctx in s["context"]:
            check(ctx not in used, f"slot {s['slot']}: {ctx} is context only, never a proof support")
            pending_seen.add(ctx)
    # informational: the review state of each context result today (a later promotion does not fail this check)
    for ctx in sorted(pending_seen):
        d = next(p for p in RES.iterdir() if p.is_dir() and (p / "check.toml").exists()
                 and tomllib.load(open(p / "check.toml", "rb"))["id"] == ctx)
        rev = next(l for l in (d / "RESULT.md").read_text().splitlines() if l.startswith("- Review:"))
        state_now = "established" if ctx in est else "partial" if ctx in par else "pending"
        print(f"     context {ctx}: STATE.md {state_now}; header {rev[len('- Review:'):].strip()[:40]}")
    check(len(pending_seen) == 14, "fourteen pending s2 results are cited as context only")

    # ---------------------------------------------------------------------------------------------- Part B
    print("Part B: the base slot on all 768 classes (synthematic totals rebuilt from the coordinates)")
    from cathedral_engine import geometry, histories
    from cathedral_engine.fields import PHI
    P = geometry.vertices("icosahedron")
    AP = geometry.antipodal_pairs()
    zero = 0 * PHI

    def dot(u, v):
        s = zero
        for a, b in zip(u, v):
            s = s + a * b
        return s

    adj = lambda i, j: dot(P[i], P[j]) == PHI
    check(all(sum(adj(i, j) for j in range(12) if j != i) == 5 for i in range(12)), "icosahedron: dot = phi is the edge relation (degree 5)")
    bis = {}
    for a, b in combinations(range(6), 2):
        u = AP[a][0]
        nb = [v for v in AP[b] if adj(u, v)]
        check(len(nb) == 1, f"axes {a},{b}: exactly one antipode of axis {b} is adjacent to vertex {u}") if a == 0 and b == 1 else None
        assert len(nb) == 1
        bis[frozenset((a, b))] = tuple(x + y for x, y in zip(P[u], P[nb[0]]))
    pairs = list(bis)
    frames = []
    for p in pairs:
        f = frozenset([p] + [q for q in pairs if q != p and dot(bis[p], bis[q]) == zero])
        if f not in frames:
            frames.append(f)
    check(len(frames) == 5 and all(len(f) == 3 and len(set().union(*f)) == 6 for f in frames),
          "the 15 two-fold axes (bisectors of axis pairs) form 5 orthogonal frames, each a syntheme of the 6 axes")
    TOTAL = frozenset(frames)
    rots = [a for a, _ in histories.a5_axis_actions()]
    check(all(frozenset(frozenset(frozenset(r[x] for x in p) for p in f) for f in TOTAL) == TOTAL for r in rots),
          "the frame total is A5-invariant (all 60 rotations)")
    # all synthematic totals on 6 digits, and the digit rotation
    duads = [frozenset(d) for d in combinations(range(6), 2)]
    synth = [frozenset(s) for s in combinations(duads, 3) if len(set().union(*s)) == 6]
    totals = [frozenset(t) for t in combinations(synth, 5) if len(set().union(*t)) == 15]
    check(len(synth) == 15 and len(totals) == 6, "6 points: 15 synthemes, 6 synthematic totals")
    rho = lambda t: frozenset(frozenset(frozenset((x + 1) % 6 for x in d) for d in s) for s in t)
    fixed = [t for t in totals if rho(t) == t]
    T0 = frozenset(frozenset(frozenset(map(int, d)) for d in s.split("|"))
                   for s in "01|23|45 02|14|35 03|15|24 04|13|25 05|12|34".split())
    check(fixed == [T0], "exactly one total is fixed by the digit rotation: T0 = 01|23|45 02|14|35 03|15|24 04|13|25 05|12|34")

    def pulled(D):
        inv = {D[j] // 2: j for j in range(6)}
        return frozenset(frozenset(frozenset(inv[x] for x in p) for p in f) for f in TOTAL)

    classes = histories.a5_classes()
    check(len(classes) == 768, "768 proper-A5 classes (engine, from the 46,080 signed dictionaries)")
    TD = {D: pulled(D) for D in classes}
    check(all(TD[D] in totals for D in classes), "every class pulls the frame total back to a synthematic total of the digits")
    byT = Counter(TD.values())
    check(sorted(byT.values()) == [128] * 6, "each of the 6 totals occurs on exactly 128 classes")
    FT = {D for D in classes if TD[D] == T0}
    orbs = histories.q24_orbits()
    ft_orbs = [o for o in orbs if o <= FT]
    check(len(orbs) == 96 and all(o <= FT or not (o & FT) for o in orbs) and len(ft_orbs) == 16,
          "FT (T_D = T0) is a union of Q24 orbits: exactly 16 of the 96 (128 classes)")
    SEL = set(histories.selected_orbit()["classes"])
    check(SEL <= FT, "the bridge orbit (Q64 / Q65 orbit 1, engine) satisfies FT")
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
    O = {"1": set(g65["O1"]), "3": set(g65["O3"]), "5": set(g65["O5"]), "X": set(g65["X"])}
    check(O["1"] == SEL and all(len(v) == 8 for v in O.values()), "Q65's base B: four orbits of 8 classes, orbit 1 = bridge orbit")
    check(all(v <= set(classes) for v in O.values()), "the base orbits are sets of engine class representatives")
    ftB = [b for b in O if O[b] <= FT]
    check(ftB == ["1"] and all(not (O[b] & FT) for b in "35X"), "inside B, FT holds on orbit 1 only (none of 3, 5, X meets it)")
    tot_of = {b: {TD[D] for D in O[b]} for b in O}
    check(all(len(v) == 1 for v in tot_of.values()), "each base orbit pulls back one total")
    def rho_orbit(tt):
        o, x = {tt}, tt
        for _ in range(6):
            x = rho(x); o.add(x)
        return o
    sizes = Counter(len(rho_orbit(tt)) for tt in totals)
    check(sizes == Counter({1: 1, 2: 2, 3: 3}), "the digit rotation acts on the 6 totals with orbits of sizes 1 (T0), 2, 3")
    Ta, Tb, T1 = (next(iter(tot_of[b])) for b in ("3", "5", "1"))
    check(T1 == T0 and next(iter(tot_of["X"])) == Ta, "orbits 3 and X pull back the same total T_a; orbit 1 pulls back T0")
    check(Tb == rho(Ta) and Ta != Tb and rho(rho(Ta)) == Ta, "orbit 5 pulls back T_b = rho(T_a): {T_a, T_b} is the rotation's 2-cycle")
    check(all(rho(rho(tt)) == tt for tt in (T0, Ta, Tb)) and all(rho(tt) != tt for tt in (Ta, Tb)),
          "so rho^2 preserves the pulled-back frames on every base orbit, rho itself on orbit 1 only")
    for nm, tt in (("T_a", Ta), ("T_b", Tb)):
        cl = {D for D in classes if TD[D] == tt}
        check(sum(1 for o in orbs if o <= cl) == 16 and all(o <= cl or not (o & cl) for o in orbs),
              f"{nm} holds on 128 classes = 16 Q24 orbits")
    FT2 = {D for D in classes if rho(rho(TD[D])) == TD[D]}
    check(len(FT2) == 384 and all(O[b] <= FT2 for b in O), "FT2 (rho^2 permutes the frames) holds on 384 classes, all of B among them")

    # ---------------------------------------------------------------------------------------------- Part L
    print("Part L: the lift slot")
    pre = {}
    for x in range(64):
        pre.setdefault((2 * x) % 64, set()).add(x)
    check(all(pre[2 * y] == {y, y + 32} for y in range(32)) and len(pre) == 32,
          "URT predecessors: 2y and 2y+1 have exactly the predecessors y and y+32 (32 disjoint 2x2 blocks)")
    print("     a lift chooses one of the two matchings in each block: 2^32 =", 2 ** 32, "lifts")
    s0 = histories.sigma_lift(0)
    s1 = histories.sigma_lift(histories.SIGMA1_BETA)
    for nm, s in (("sigma_0", s0), ("sigma_1", s1)):
        check(sorted(s) == list(range(64)) and all(s[x] // 2 == (2 * x) % 64 // 2 for x in range(64)),
              f"{nm} is a lift: a permutation with sigma(x) in {{2x, 2x+1}} mod 64")
    check(s0 != s1, "sigma_0 and sigma_1 are different lifts")

    # ---------------------------------------------------------------------------------------------- Part N
    print("Part N: the time-generator branch (real logarithms of the recurrence)")
    import sympy as sp
    phi = (1 + sp.sqrt(5)) / 2
    th = 2 * sp.pi / phi ** 2
    r = sp.nsimplify(sp.simplify(th / sp.pi))
    check(sp.simplify(r - (3 - sp.sqrt(5))) == 0, "theta/pi = 2/phi^2 = 3 - sqrt5")
    check((3 - sp.sqrt(5)).is_rational is False and sp.Integer(0) < 3 - sp.sqrt(5) < 1,
          "3 - sqrt5 is irrational and lies in (0, 1): sin theta != 0 and 0 < theta < pi")
    t, p_, q_, r_, s_ = sp.symbols("t p q r s", real=True)
    Rt = sp.Matrix([[sp.cos(t), -sp.sin(t)], [sp.sin(t), sp.cos(t)]])
    Lg = sp.Matrix([[p_, q_], [r_, s_]])
    comm = (Lg * Rt - Rt * Lg).applyfunc(sp.simplify)
    sol = sp.solve([e / sp.sin(t) for e in comm], [q_, s_], dict=True)
    check(sol == [{q_: -r_, s_: p_}], "a real 2x2 L commuting with R(theta), sin theta != 0, is L = aI + bJ")
    a, b = sp.symbols("a b", real=True)
    E = sp.simplify((sp.Matrix([[a, -b], [b, a]])).exp())
    check(sp.simplify(E - sp.exp(a) * sp.Matrix([[sp.cos(b), -sp.sin(b)], [sp.sin(b), sp.cos(b)]])) == sp.zeros(2),
          "exp(aI + bJ) = e^a R(b)")
    check(sp.simplify(sp.exp(2 * (sp.log(sp.pi) - 1)) - (sp.pi / sp.E) ** 2) == 0,
          "det: e^{2a} = (pi/e)^2 forces the real a = ln pi - 1")
    n = sp.symbols("n", integer=True)
    check(sp.simplify(sp.cos(th + 2 * sp.pi * n) - sp.cos(th)) == 0 and sp.simplify(sp.sin(th + 2 * sp.pi * n) - sp.sin(th)) == 0,
          "b = theta + 2 pi n gives exp(L_n) = M for every integer n; b = -theta is excluded by sin theta != 0")
    fro = lambda k: 2 * (sp.log(sp.pi) - 1) ** 2 + 2 * (th + 2 * sp.pi * k) ** 2
    check(all(sp.simplify(fro(k) - fro(0)) > 0 for k in range(-5, 6) if k), "||L_n||_F^2 > ||L_0||_F^2 for 0 < |n| <= 5")
    check(sp.simplify(2 * sp.pi - th - th) > 0, "2 pi - theta > theta, so |theta + 2 pi n| > theta for every n != 0: n = 0 is the unique minimiser")

    # ---------------------------------------------------------------------------------------------- Part T
    print("Part T: the transport slot (clock-gauge covariance of real-linear transports)")
    al = sp.symbols("alpha", real=True)
    A = sp.Matrix(2, 2, sp.symbols("A0:4"))
    B = sp.Matrix(2, 2, sp.symbols("B0:4"))
    y = sp.Matrix(sp.symbols("y0:2"))
    Tm = lambda v: A * v + B * v.conjugate()
    defect = (Tm(sp.exp(sp.I * al) * y) - sp.exp(sp.I * al) * Tm(y)).expand()
    check(sp.simplify(defect - (sp.exp(-sp.I * al) - sp.exp(sp.I * al)) * B * y.conjugate()) == sp.zeros(2, 1),
          "T(e^{i alpha} y) - e^{i alpha} T y = (e^{-i alpha} - e^{i alpha}) B conj(y)")
    col = defect.subs(al, sp.pi / 2).subs({y[0]: 1, y[1]: 0})
    check(sp.simplify(col - (-2 * sp.I) * B[:, 0]) == sp.zeros(2, 1),
          "at alpha = pi/2, y = e_j the defect is -2i times column j of B: covariance for all alpha iff B = 0")

    # ---------------------------------------------------------------------------------------------- Part M
    print("Part M: the 24 clock modes")
    ok_nonzero = ok_distinct = True
    for m in range(24):
        x = 2 * (3 - sp.sqrt(5)) - sp.Rational(m, 12)      # psi_m / pi
        ok_nonzero &= (x / 2).is_rational is False          # psi_m not in 2 pi Z
    for m1, m2 in combinations(range(24), 2):
        dlt = sp.Rational(m2 - m1, 12)                      # (psi_m1 - psi_m2) / pi
        ok_distinct &= (dlt / 2).is_integer is False
    check(ok_nonzero, "psi_m = 2 theta - 2 pi m/24 is never 0 mod 2 pi (m = 0..23): the golden holonomy excludes no mode")
    check(ok_distinct, "the 24 modes are pairwise distinct mod 2 pi")

    # ---------------------------------------------------------------------------------------------- Part P
    print("Part P: the slot table of M")
    check(len(SLOTS) == 9 and len({s["slot"] for s in SLOTS}) == 9, "nine slots: D, sigma, c, T, m, n, R, a, dt")
    nonsingle = [s["slot"] for s in SLOTS]
    check(all(s["cut"] for s in SLOTS), "every slot names its minimal cut (a postulate or an external number)")
    print("     slot | moduli | minimal cut")
    for s in SLOTS:
        print(f"     {s['slot']:5s} | {s['moduli'][:70]} | {s['cut'][:60]}")
    print(f"     coupled block of the record: (D, sigma, chronology); non-singleton slots: {nonsingle}")
    print(f"PASS: {N_CHECKS} checks in {time.time() - T_START:.1f} s (sandbox).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
