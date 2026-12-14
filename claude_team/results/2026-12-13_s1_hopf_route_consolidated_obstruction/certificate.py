#!/usr/bin/env python3
"""P1.4 consolidated: the Hopf route's branch table, keyed to Con's open datum (dd)(i), (dd)(ii) and C3 vs PC.

Run from this folder:  python certificate.py [--full]
Exit 0 iff every check passes.  Prints the branch table.

Part A  provenance.  Each cited result folder exists and its check.toml names the expected id and problem, gating = true.
Part B  re-execution.  The fast branch-deciding certificates (P1.4g, h, i, j, k) run as subprocesses from their own
        folders: exit 0, no FAIL line, and the pinned check count in their summary line.  With --full, also P1.4c, d, e, f
        (about 4 more minutes in the sandbox; each is a gating team-CI check of its own on every push).
Part C  independent exact checks of the axis arithmetic, from stdlib Fraction and the engine's native A5 on the
        icosahedron's vertices and on the 64 axis codes (cathedral_engine.geometry / histories):
        C1  the central element eps of U(1)^12 on the charged sheets n = +-2, +-4;
        C2  code orbits, stabilisers, their orbits on the 12 vertices, charge lattices and eps-phase sets (compact torus);
        C3  the covers R^12/Lambda_d between U(1)^12 and R^12/Lambda_6 (d | 6): which admit P1.4h's and P1.4i's escapes;
        C4  P1.4f's reading of C3 together with C: a non-zero lift lives on exactly one charged pair, {+-2} or {+-4}.
Part D  the branch table: every (gauge group, source action) cell is covered, every decided row cites registered checks,
        EMPTY is monotone along the C3/PC axis, and every OPEN row carries a next step.

No measured or fitted value enters.  delta_star and delta_cl do not enter.
"""
import argparse
import itertools
import math
import re
import subprocess
import sys
import time
import tomllib
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULTS = HERE.parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from cathedral_engine import geometry as G          # noqa: E402
from cathedral_engine import histories as HS        # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--full", action="store_true", help="also re-execute the slow cited certificates P1.4c, d, e, f")
ARGS = ap.parse_args()

T0 = time.time()
NCHK = 0
FAILS = []


def check(cond, msg):
    global NCHK
    NCHK += 1
    print(("  ok   " if cond else "  FAIL ") + msg)
    if not cond:
        FAILS.append(msg)


# key -> (folder, check id, pinned check count, re-run by default)
CITED = {
    "P1.4c": ("2026-12-06_s1_hopf_c11_frame_section_scale", "s1.hopf_c11_frame_section_scale", 50, False),
    "P1.4d": ("2026-12-06_s1_hopf_c_product_compatibility", "s1.hopf_c_product_compatibility", 38, False),
    "P1.4e": ("2026-12-06_s1_hopf_general_lift_pc", "s1.hopf_general_lift_pc", 34, False),
    "P1.4f": ("2026-12-07_s1_hopf_fibre_star_c3", "s1.hopf_fibre_star_c3", 18, False),
    "P1.4g": ("2026-12-07_s1_hopf_pc4_c_real_points", "s1.hopf_pc4_c_real_points", 12, True),
    "P1.4h": ("2026-12-07_s1_hopf_joined_c10_c12_c13", "s1.hopf_joined_c10_c12_c13", 20, True),
    "P1.4i": ("2026-12-07_s1_hopf_central_element_c10", "s1.hopf_central_element_c10", 29, True),
    "P1.4j": ("2026-12-13_s1_hopf_h64_weight_classes", "s1.hopf_h64_weight_classes", 51, True),
    "P1.4k": ("2026-12-13_s1_hopf_h64_cap_degree1", "s1.hopf_h64_cap_degree1", 59, True),
}

# ----------------------------------------------------------------------------------------------------------------------
print("Part A: provenance of the cited checks")
for key, (folder, cid, n, fast) in CITED.items():
    d = RESULTS / folder
    ok = (d / "certificate.py").is_file() and (d / "RESULT.md").is_file() and (d / "check.toml").is_file()
    meta = tomllib.loads((d / "check.toml").read_text()) if ok else {}
    check(ok and meta.get("id") == cid and meta.get("problem") == key and meta.get("gating") is True
          and meta.get("lane") == "s1",
          f"A {key}: {folder} holds certificate.py, RESULT.md and check.toml with id = {cid}, problem = {key}, gating")

# ----------------------------------------------------------------------------------------------------------------------
print("Part B: re-execution of the branch-deciding certificates" + (" (--full)" if ARGS.full else " (fast set)"))
COUNT_RE = re.compile(r"CERTIFIED \((\d+) checks|^(\d+) checks, 0 failures", re.M)
for key, (folder, cid, n, fast) in CITED.items():
    if not (fast or ARGS.full):
        print(f"  --   B {key} ({cid}) not re-run here (slow); it is a gating team-CI check of its own; use --full")
        continue
    t = time.time()
    try:
        p = subprocess.run([sys.executable, "certificate.py"], cwd=RESULTS / folder, capture_output=True, text=True,
                           timeout=900)
        rc, out = p.returncode, p.stdout
    except subprocess.TimeoutExpired:
        rc, out = None, ""
    m = COUNT_RE.search(out)
    got = int(m.group(1) or m.group(2)) if m else None
    bad = [ln for ln in out.splitlines() if ln.startswith("  FAIL") or "CERTIFICATE FAILED" in ln]
    check(rc == 0 and got == n and not bad,
          f"B {key} ({cid}) re-executed: exit {rc}, {got} checks (pinned {n}), {len(bad)} FAIL lines, "
          f"{time.time() - t:.1f} s")

# ----------------------------------------------------------------------------------------------------------------------
print("Part C1: the central element eps = (2 pi/12)(1,...,1) of U(1)^12 on the charged sheets")
SHEETS = (2, -2, 4, -4)
PH = {n: Fraction(n, 12) % 1 for n in SHEETS}
check([PH[n] for n in SHEETS] == [Fraction(1, 6), Fraction(5, 6), Fraction(1, 3), Fraction(2, 3)]
      and len(set(PH.values())) == 4 and Fraction(0) not in PH.values(),
      "C1 eps acts on sheets 2, -2, 4, -4 by the turns 1/6, 5/6, 1/3, 2/3: non-trivial and pairwise distinct")

# ----------------------------------------------------------------------------------------------------------------------
print("Part C2: H64 codes under the native A5 (engine), charge lattices and eps-phase sets (compact torus)")
ROT = [g for g, _ in G.a5_rotations()]
ACT = HS.a5_on_codes()
check(len(ROT) == 60 and len(set(ROT)) == 60 and len(ACT) == 60 and len(set(ACT)) == 60,
      "C2 60 rotations act faithfully on the 12 vertices and on the 64 axis codes")
check(all(frozenset(ROT[i][v] for v in HS.chosen(x)) == HS.chosen(ACT[i][x]) for i in range(60) for x in range(64)),
      "C2 the code action is the vertex action on the chosen 6-sets (all 60 x 64 pairs)")
orbits, seen = [], set()
for x in range(64):
    if x not in seen:
        o = frozenset(ACT[i][x] for i in range(60))
        seen |= o
        orbits.append(o)
check(sorted(len(o) for o in orbits) == [12, 12, 20, 20], "C2 the 64 codes form 4 orbits, 12 + 12 + 20 + 20")


def vertex_orbits(stab):
    out, done = [], set()
    for v in range(12):
        if v not in done:
            o = {ROT[i][v] for i in stab}
            done |= o
            out.append(len(o))
    return tuple(sorted(out))


LAT = {}                       # orbit -> gcd of the stabiliser's orbit sizes on the 12 vertices (the charge lattice)
for o in orbits:
    data = set()
    for x in o:
        stab = [i for i in range(60) if ACT[i][x] == x]
        data.add((len(stab), vertex_orbits(stab)))
    (order, vo), = data
    LAT[o] = math.gcd(*vo)
    want = ((5, (1, 1, 5, 5)) if len(o) == 12 else (3, (3, 3, 3, 3)))
    check((order, vo) == want,
          f"C2 orbit of size {len(o)}: every stabiliser has order {order} and vertex orbits {vo}; charge lattice "
          f"{LAT[o]}Z")
c3codes = frozenset().union(*[o for o in orbits if len(o) == 20])
cap = frozenset().union(*[o for o in orbits if len(o) == 12])
check(HS.uh_support() == c3codes, "C2 im U_h (the hidden 8) is supported exactly on the 40 C3-codes (engine uh_support)")
PAIRS = {frozenset(p) for p in G.antipodal_pairs()}
fixed_ok = True
for x in range(64):
    stab = [i for i in range(60) if ACT[i][x] == x]
    fx = frozenset(v for v in range(12) if all(ROT[i][v] == v for i in stab))
    fixed_ok &= ((fx in PAIRS and len(fx & HS.chosen(x)) == 1) if x in cap else not fx)
check(fixed_ok, "C2 a C3-code's stabiliser fixes no vertex; a cap/anti-cap code's C5 fixes exactly one antipodal pair "
      "{c, -c}, and the code holds exactly one of the two (its centre c(x))")
check(all(len(HS.chosen(x)) == 6 for x in range(64)),
      "C2 indicator grading w(x) = 1_x: every code has charge 6 (and it is covariant by the code-action check above)")


def phases(m):                 # eps-phases of all monomials of any degree in variables whose charges lie in mZ
    g = math.gcd(m, 12)
    return {Fraction(k * g, 12) % 1 for k in range(12)}


PSET = {"hidden 8 (P1.4i item 1: constant weights, 12Z)": phases(12), "C3-codes (3Z)": phases(3),
        "indicator grading (6Z)": phases(6), "cap/anti-cap codes (Z)": phases(1)}
check(PSET["C3-codes (3Z)"] == {Fraction(k, 4) for k in range(4)}
      and PSET["indicator grading (6Z)"] == {Fraction(0), Fraction(1, 2)}
      and PSET["hidden 8 (P1.4i item 1: constant weights, 12Z)"] == {Fraction(0)},
      "C2 eps-phase sets: hidden 8 {0}; C3-codes {0, 1/4, 1/2, 3/4}; indicator {0, 1/2}")
for name, ps in PSET.items():
    hit = sorted(set(PH.values()) & ps)
    if name.startswith("cap"):
        check(hit == sorted(PH.values()), f"C2 {name}: phases contain every sheet phase, so eps does not obstruct")
    else:
        check(hit == [], f"C2 {name}: disjoint from the sheet phases, so eps kills every coupling into +-2, +-4")

# ----------------------------------------------------------------------------------------------------------------------
print("Part C3: covers R^12/Lambda_d between U(1)^12 (d = 1) and R^12/Lambda_6, Lambda_d = {k : sum k = 0 mod d}")


def gens(d):                   # a Z-basis of Lambda_d: e_i - e_(i+1) (i < 11) and d e_0
    out = []
    for i in range(11):
        k = [0] * 12
        k[i], k[i + 1] = 1, -1
        out.append(k)
    out.append([d] + [0] * 11)
    return out


def is_char(w, d):
    return all(sum(Fraction(a) * b for a, b in zip(w, k)).denominator == 1 for k in gens(d))


def esc_A(d):                  # P1.4h: integral (inert) source, matter weight n e_j + c_n 1 with c_n = -n/12
    return all(is_char([Fraction(n) * (j == 0) - Fraction(n, 12) for j in range(12)], d) for n in SHEETS)


def esc_B(d):                  # P1.4i item 3: source weight +-1/6 per site, integral matter
    return all(is_char([s * Fraction(1, 6)] * 12, d) for s in (1, -1))


ADMIT = {d: (esc_A(d), esc_B(d)) for d in (1, 2, 3, 6)}
check(ADMIT == {1: (False, False), 2: (False, False), 3: (False, False), 6: (True, True)},
      f"C3 escapes admitted (A: c_n = -n/12, B: w = +-1/6) by d = 1, 2, 3, 6: {ADMIT}; only the 6-fold cover")
check(not is_char([Fraction(1, 6)] + [Fraction(0)] * 11, 6) and is_char([Fraction(7, 6)] + [Fraction(1, 6)] * 11, 6),
      "C3 the characters of R^12/Lambda_6 are Z^12 + (1/6)Z(1,...,1): a lone 1/6 is not one, 1/6 (1,...,1) + e_0 is")
check(all(sum(k) % 6 == 0 for k in gens(6)) and all(sum(k) % d == 0 for d in (1, 2, 3) for k in gens(6)),
      "C3 Lambda_6 lies in every Lambda_d with d | 6 (so these are exactly the intermediate covers)")

# ----------------------------------------------------------------------------------------------------------------------
print("Part C4: C3 (P1.4f's reading T sigma(t) = R_(z^(kt)) T, k != 0, 5 mod 10) with charge conjugation C")
UNITS = [k for k in range(10) if k % 5]
check(all(len({(-n * k) % 10 for n in SHEETS}) == 4 for k in UNITS)
      and all(len({(-n * k) % 10 for n in SHEETS}) == 1 for k in (0, 5)),
      "C4 R_(z^k) has 4 distinct eigenvalues on the sheets 2, -2, 4, -4 iff k != 0, 5 (V_n: f(qz^k) = zeta^(-nk) f(q))")
reach_all, reach_C = set(), set()
for k in UNITS:
    for r in (1, 2):           # sigma(1) = 1_4 (x) s has at most 2 eigenvalues (P1.4f lemma: End_A5(H8 (x) C) = M_2(C))
        for E in itertools.combinations(range(10), r):
            S = frozenset(n for n in SHEETS if (-n * k) % 10 in E)
            reach_all.add(S)
            if S == frozenset(-n for n in S):          # C: T_n != 0 iff T_-n != 0
                reach_C.add(S)
check(max(len(S) for S in reach_all) == 2, "C4 every C3 lift lands in at most 2 sheets (P1.4f item 2, re-enumerated)")
check(reach_C == {frozenset(), frozenset({2, -2}), frozenset({4, -4})},
      "C4 with C a non-zero C3 lift lives on exactly one charged pair {+-2} or {+-4}: it never feeds both |n| = 2 and 4")
check(frozenset({2}) in reach_all and frozenset({2}) not in reach_C,
      "C4 the literal C3 (charge-2 source into sheet 2 only) is a C3 lift that C kills")

# ----------------------------------------------------------------------------------------------------------------------
print("Part D: the branch table")
# Constraint atoms on the linear lifts T: H8 -> (+)_n V_n^15 (C and C11-Q60 always imposed on these rows):
#   C3 = P1.4f's C3 reading; PC4 = product compatibility on +-4; PC2 = PC on +-2 (PC_all = PC4 + PC2).
ROWS = [
    # id, group, source, C3/PC set (None = axis not formulated or moot), verdict, lift set, checks, strength, next
    ("K1", "K", "H8", None, "EMPTY", "-", ["P1.4i"], "every degree, any F (polynomial or not, link-dressed or not)", ""),
    ("K2", "K", "H64/indicator", None, "EMPTY", "-", ["P1.4j"],
     "every degree: monomials executed; non-polynomial F by a text step (eps^2)", ""),
    ("K3", "K", "H64/monomial: C3-codes", None, "EMPTY", "-", ["P1.4j"],
     "every degree on the 40 C3-codes (hidden 8 included): every F_n monomial needs a cap/anti-cap variable", ""),
    ("K4", "K", "H64/monomial: link-free degree 1", None, "EMPTY", "-", ["P1.4k"],
     "every code-monomial grading, every integral c_n, linear or antilinear, all 240 identifications", ""),
    ("K5", "K", "H64/centre: degree 1, link order <= 2", None, "FAMILY", "-", ["P1.4k"],
     "under C10 + A5 only: covariant iff Q = n, c_n = 0; per sheet 3 complex couplings (g1 line, g2/g2' plane), "
     "2 vacuum-visible; C10 and A5 fix none; C11, C12, C13 not imposed",
     "C11 on the centre-graded span (T1'T1 in End_A5(C[cap]) = C^4: at a = 0 the A5-invariant cap vector feeds no "
     "sheet) and the pole C13"),
    ("K6", "K", "H64/centre: degree >= 2 or link order >= 3", None, "OPEN", "-", [], "not built",
     "C11 on the centre-graded span (T1'T1 in End_A5(C[cap]) = C^4) and the pole (C13), then degree 2"),
    ("K7", "K", "H64/other monomial gradings: link-dressed", None, "OPEN", "-", ["P1.4j"],
     "single-monomial criterion only (charge matching sum W = n, P1.4j item 6); A5 assembly not built",
     "assemble the rank-4 cap gradings (a e_c + b e_-c + c' N(c) + d' N(-c)) as P1.4k did for the centre"),
    ("K8", "K", "H64/non-monomial gradings", None, "OPEN", "-", ["P1.4j"],
     "characters only: each Ind_C5(lambda != 1), Ind_C3(lambda != 1) holds chi_4 once and fits in H64; "
     "dihedral types not enumerated", "enumerate the D3, D5, V4 weight-orbit types; ask whether U_h, M or the Hopf "
     "fibre defines a torus action with an Ind_C5(lambda_n) cap part"),
    ("V0", "Cov", "H8", None, "C10 SAT", "-", ["P1.4i", "P1.4h"],
     "C10 is satisfiable: escapes A (c_n = -n/12, inert source) and B (w = +-1/6, integral matter) are characters "
     "of R^12/Lambda_6 and of no smaller cover (C3 here)", ""),
    ("V1", "Cov", "H8: linear lifts", frozenset({"C3", "PC4"}), "EMPTY", "T = 0", ["P1.4f"],
     "C3 confines T to <= 2 sheets, where PC4 has only T = 0", ""),
    ("V2", "Cov", "H8: linear lifts", frozenset({"C3", "PC4", "PC2"}), "EMPTY", "T = 0", ["P1.4f"],
     "a fortiori from V1", ""),
    ("V3", "Cov", "H8: linear lifts", frozenset({"PC4", "PC2"}), "FAMILY", "FINITE: 0 and the 20 pullbacks",
     ["P1.4e", "P1.4h"], "lifts complete (zero-dim Groebner, 21 standard monomials), all c = d/6, 4 free Z5-orbits; "
     "C13 cuts nothing (lift-independent pole); C12 = g free", ""),
    ("V4", "Cov", "H8: linear lifts", frozenset({"PC4"}), "FAMILY", ">= 70 lifts (14 C-real Z5-orbits)",
     ["P1.4g", "P1.4h", "P1.4f"], "certified: 14 orbits, c/d in {1/6, 0.26506.., 0.10625.., 0.019835..} at least; "
     "finiteness only in a sandbox Groebner run (P1.4f item 4, not gated; farm job timed out); g free", ""),
    ("V5", "Cov", "H8: linear lifts", frozenset({"C3"}), "OPEN", "on one pair {+-2} or {+-4} (C4 here)",
     ["P1.4f"], "C3 + C confine T to one charged pair; C11-Q60 and C13 on that pair not executed",
     "impose C11-Q60 (a = b = d/c, s = 0) on T = T_n + T_-n for each sigma of P1.4f's reading, then C13"),
    ("V6", "Cov", "H8: linear lifts", frozenset(), "FAMILY", "FAMILY: (c, lambda) = (d/(6s^2), s)",
     ["P1.4c", "P1.4d"], "the 2I metric c is free; C picks t = 0 on the per-sheet frame segment; g free", ""),
    ("V7", "Cov", "H8: (1,1,2,2) class, w = +-1/6", None, "OPEN", "2 + 3 coefficients", ["P1.4i"],
     "C10-covariant; C11, C13, PC not imposed; Q55's transport T2(a) not built",
     "build the gauge transport T2(a) (w = 1/6) and impose C11, C13 on the 2 + 3 coefficients"),
    ("V8", "Cov", "H64/monomial: link-free degree 1", None, "EMPTY", "-", ["P1.4k"],
     "TEXT: P1.4k item 4's proof uses c_n only through the A5-fixed vector c_n(1,...,1), so it holds for real c_n; "
     "executed support P1.4k E1-E3 (integral |c_n| <= 3)", ""),
    ("V9", "Cov", "H64/all other gradings and degrees", None, "OPEN", "-", [],
     "the fractional shifts remove eps; nothing classified", "the cover's weight classes on H64 (P1.4j with "
     "Z^12 + (1/6)Z(1,...,1) weights)"),
]
SOURCES_K = {"H8", "H64/indicator", "H64/monomial: C3-codes", "H64/monomial: link-free degree 1",
             "H64/centre: degree 1, link order <= 2", "H64/centre: degree >= 2 or link order >= 3",
             "H64/other monomial gradings: link-dressed", "H64/non-monomial gradings"}
check({r[2] for r in ROWS if r[1] == "K"} == SOURCES_K,
      "D every compact-torus source action (hidden 8; H64 indicator, code-monomial, centre, other, non-monomial) "
      "has a row")
check({r[2] for r in ROWS if r[1] == "Cov"} >= {"H8", "H8: linear lifts", "H64/monomial: link-free degree 1",
                                                "H64/all other gradings and degrees"},
      "D every cover-branch source action has a row")
AX = [r for r in ROWS if r[3] is not None]
check(sorted(sorted(r[3]) for r in AX) == sorted(sorted(s) for s in
      [{"C3", "PC4"}, {"C3", "PC4", "PC2"}, {"PC4", "PC2"}, {"PC4"}, {"C3"}, set()]),
      "D the C3/PC axis on the cover's linear lifts has one row per constraint set: C3+PC4, C3+PC_all, PC_all, PC4, "
      "C3, none")
mono = True
for a, b in itertools.permutations(AX, 2):
    if a[3] <= b[3]:                                   # b imposes more
        if a[4] == "EMPTY" and b[4] != "EMPTY":
            mono = False
        if b[4] in ("FINITE", "FAMILY") and a[4] == "EMPTY":
            mono = False
check(mono, "D EMPTY is monotone along the C3/PC axis (no stronger set is non-empty while a weaker one is empty)")
known = set(CITED)
check(all(r[4] == "OPEN" or (r[6] and set(r[6]) <= known) for r in ROWS),
      "D every decided row cites at least one registered, gating check from Part A")
check(all(r[4] != "OPEN" or r[8] for r in ROWS), "D every OPEN row carries a next concrete attempt")
check(all(r[4] in ("EMPTY", "FINITE", "FAMILY", "OPEN", "C10 SAT") for r in ROWS)
      and not [r for r in ROWS if r[4] in ("EMPTY", "FINITE", "FAMILY") and r[1] == "K" and r[2] == "H8"
               and r[4] != "EMPTY"],
      "D verdicts are drawn from EMPTY / FINITE / FAMILY / OPEN (plus V0's C10 statement); the compact H8 row is EMPTY")
closed = [r for r in ROWS if r[4] in ("EMPTY", "FINITE", "FAMILY") and not r[8]]
check(all(r[4] == "EMPTY" or "g free" in r[7] for r in closed) and {r[0] for r in closed if r[4] == "FAMILY"}
      == {"V3", "V4", "V6"},
      "D OBSTRUCTION (table consistency): every row closed under C10, C11-Q60 and C13 is EMPTY or a FAMILY with the "
      "coupling g (C12) free (V3, V4, V6, by P1.4h); K5 is a FAMILY under C10 + A5 with C11-C13 still to impose")

print()
print("BRANCH TABLE (K = compact U(1)^12, integral charges; Cov = 6-fold cover R^12/Lambda_6).  C and C11-Q60 are")
print("imposed on every 'linear lifts' row, with the cover's matter shift c_n = -n/12 (P1.4h); the C3/PC column applies")
print("only there.  A row with NEXT is not closed.")
w = (3, 4, 44, 13, 8)
print(f"{'id':<{w[0]}} {'G':<{w[1]}} {'source action':<{w[2]}} {'C3/PC':<{w[3]}} {'verdict':<{w[4]}} checks | scope")
for r in ROWS:
    ax = "-" if r[3] is None else ("+".join(sorted(r[3])) or "none")
    print(f"{r[0]:<{w[0]}} {r[1]:<{w[1]}} {r[2]:<{w[2]}} {ax:<{w[3]}} {r[4]:<{w[4]}} "
          f"{','.join(r[6]) or '-'} | lifts: {r[5]}; {r[7]}" + (f"; NEXT: {r[8]}" if r[8] else ""))

dt = time.time() - T0
print()
if FAILS:
    print(f"CERTIFICATE FAILED: {len(FAILS)} of {NCHK} checks ({dt:.1f} s)")
    sys.exit(1)
print(f"OBSTRUCTION CERTIFIED ({NCHK} checks, {dt:.1f} s), executed{' with --full' if ARGS.full else ''}:")
print("(1) compact torus: the hidden 8, the indicator grading and every C3-code channel are EMPTY at every degree, and")
print("    no code-monomial grading has a link-free degree-1 coupling; the centre-graded cap channel is a FAMILY under")
print("    C10 + A5 (3 free complex couplings per sheet at link order <= 2, C11-C13 not imposed); the rest is OPEN;")
print("(2) 6-fold cover: escapes A (all four sheets) and B are characters only at d = 6 among d | 6 (the +-4 pair")
print("    alone already allows d = 3: red-team nit 3, checked in its review, not here); C3 + PC is EMPTY; PC_all leaves")
print("    20 lifts, all with c = d/6, and a free g; PC4 leaves >= 70 lifts on which c/d takes several values (that")
print("    they are finitely many rests on an un-gated sandbox Groebner run; the farm job timed out), g free; C3 alone is")
print("    OPEN (one pair);")
print("(3) no closed branch gives a unique map with fixed normalisation: each is EMPTY or keeps C12 (g) free.")
sys.exit(0)
