#!/usr/bin/env python3
"""s2 · P2.3 · the consolidated c OBSTRUCTION (LEAD DIRECTIVE 2026-12-07 04:30, item 2).

K_c = H + c·Abar_D is the Q chronology (Q = Q2/2 pulled through the dictionary D and A5-twirled; Q82/Q85).
This certificate imports no new object or premise. It proves, exactly:

  Part B  (reduction, all 768 classes). [H, Abar_D] = 0 and Abar_D commutes with the seven Walsh projectors, so
          K_c = sum_l (h_l + c·lam_l) E_l with c-blind joint projectors E_l (H >= 0, Abar_D >= 0 by construction).
          Every principle that sees c only through K_c and c-blind native labels sees a finite set of affine lines.
  Part C  (the line census on the whole base B = {1, 3, 5, X}; Q65's orbits, all 32 classes). Per Walsh block, the
          exact characteristic polynomial of Abar_D (constant on each orbit), its roots (all in Q or a real quadratic
          field), the merged distinct lines (h, lam) with multiplicities, which lines the observed carriers
          (w63, S5, S3) see (exact: g_i(B)v != 0 over Q), and then, per orbit:
            (M1) all slopes lam >= 0, and the zero-slope lines;
            (M2) every pair of proportional lines (a single-ratio principle is non-selecting off these);
            (O)  every crossing c* > 0, typed observed-observed / observed-dark / dark-dark, and its distinct values;
            the first gap kink min_{lam<1} h/(1-lam), which must reproduce s2.gate_a_sigma_principles
            (48 on orbits 1 and X, 120 on orbit 3, none on orbit 5);
            the record's named values (Q85's 40/3, the gap wall 48, the (Sigma) value 48, orbit 3's kink 120) are
            elements of the crossing set of their orbit.
          On the bridge orbit the census must reproduce s2.gate_a_c_structure Classification 4 independently
          (18 lines, 38 crossings: 0 / 14 / 24; the parity line meets one line, at c = 48).
  Part D  (the constituents, executed unmodified). The four certificates this obstruction consolidates are run as
          subprocesses from their own folders and must exit 0 with their recorded check counts:
          s2.gate_a_c_structure (58), s2.gate_a_dark_line_types (44), s2.gate_a_sigma_principles (44),
          s2.gate_a_soft_lines_hecke (55).

Run from this folder:  python certificate.py            (exit 0 = every check passed)
Negative control:      python certificate.py --negative-control   (asserts an observed-observed crossing on the
                       bridge orbit, which is false; must exit 1)
Development only:      python certificate.py --dev      (stops before Part D and exits 2: never a pass)
"""
from __future__ import annotations

import contextlib
import io
import os
import pathlib
import runpy
import subprocess
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction as Fr
from math import comb

import flint
import numpy as np
import sympy as sp

HERE = pathlib.Path(__file__).resolve().parent
RES = HERE.parent
ROOT = RES.parent.parent
sys.path.insert(0, str(RES / "2026-12-04_s3_channel_resolved_susceptibility"))
sys.path.insert(0, str(ROOT))
import hidden8 as h8  # noqa: E402  (s3's exact hidden-8 source construction, reused unmodified)
from cathedral_engine import histories  # noqa: E402

NEG = "--negative-control" in sys.argv
DEV = "--dev" in sys.argv
T0 = time.time()
NCHK = 0
flint.ctx.prec = 256


def check(cond, msg):
    global NCHK
    if not bool(cond):
        print("FAIL:", msg)
        sys.exit(1)
    NCHK += 1
    print("  ok", msg)


N = 64
BLD = h8.build()
W = np.array(BLD["W"], dtype=np.int64)
H = np.array(BLD["H"], dtype=np.int64)
S3 = np.array(BLD["S3"], dtype=np.int64)
S5 = np.array(BLD["S5"], dtype=np.int64)
Q2 = histories.Q2().astype(np.int64)
CP = [np.array(p) for p in histories.a5_on_codes()]
classes = histories.a5_classes()
SEL = set(histories.selected_orbit()["classes"])
D0 = h8.D0
pc = np.array([bin(m).count("1") for m in range(N)])
w63 = W[:, 63]
HK = {k: 2 * k * (6 - k) for k in range(7)}


def A240(D):
    """240·Abar_D exactly (same construction as s2.gate_a_c_structure; checked against hidden8.abar240 on D0)."""
    idx = np.array(histories.dictionary_index(D))
    X = np.zeros((N, N), dtype=np.int64)
    X[np.ix_(idx, idx)] = Q2
    Y2 = 2 * np.eye(N, dtype=np.int64) - X          # 2(I - Q)
    Y = Y2.T @ Y2                                    # 4 (I-Q)^T (I-Q), a Gram matrix
    out = np.zeros((N, N), dtype=np.int64)
    for p in CP:
        out += Y[np.ix_(p, p)]
    return out


# ------------------------------------------------------------------------------------------------ Part B
print("Part B: the commuting-pencil reduction, exact, on all 768 classes")
check(len(classes) == 768 and D0 in SEL and len(SEL) == 8, "768 proper-A5 classes; the bridge orbit is 8 classes, D0 in it")
check(np.array_equal(A240(D0), np.array(h8.abar240(D0), dtype=np.int64)), "this twirl equals s3's hidden8.abar240 on D0")
Pi = {k: sum(np.outer(W[:, m], W[:, m]) for m in range(N) if pc[m] == k) for k in range(7)}
check(all(np.array_equal(H @ Pi[k], HK[k] * Pi[k]) for k in range(7)), "H = 2k(6-k) on Walsh block k (so H >= 0)")
ok_c = ok_w = ok_s = True
for D in classes:
    A = A240(D)
    ok_s &= np.array_equal(A, A.T)
    ok_c &= np.array_equal(H @ A, A @ H)
    ok_w &= all(np.array_equal(Pi[k] @ A, A @ Pi[k]) for k in range(7))
check(ok_s and ok_c and ok_w, "every Abar_D is symmetric, commutes with H and with all seven Walsh projectors")
print("     Abar_D = (1/240) sum_rot P Y P^T with Y = 4(I-Q)^T(I-Q) a Gram matrix, so Abar_D >= 0 by construction;")
print("     with [H, Abar_D] = 0 every K_c is sum_l (h_l + c lam_l) E_l with c-blind joint projectors E_l.")

# ------------------------------------------------------------------------------------------------ orbits (Q65)
cwd = os.getcwd()
os.chdir(ROOT)
try:
    t1 = time.time()
    with contextlib.redirect_stdout(io.StringIO()):
        g65 = runpy.run_path(str(ROOT / "research_archive/2026-11-13_q65_horizon_conditioned_selection/"
                                 "Q65_HORIZON_SELECTION_CERTIFICATE.py"))
except SystemExit as e:
    check(e.code in (0, None), f"archived Q65 certificate exited {e.code}")
finally:
    os.chdir(cwd)
ORB = {"1": sorted(g65["O1"]), "3": sorted(g65["O3"]), "5": sorted(g65["O5"]), "X": sorted(g65["X"])}
print(f"     archived Q65 certificate executed unmodified ({time.time() - t1:.1f} s)")
check(set(ORB["1"]) == SEL and all(len(v) == 8 for v in ORB.values())
      and len(set().union(*map(set, ORB.values()))) == 32, "Q65's base B = orbits 1, 3, 5, X: four disjoint orbits of 8 classes; orbit 1 = bridge")


# ------------------------------------------------------------------------------------------------ exact algebra
class QF:
    """r + s·sqrt(d), r, s in Q, d squarefree >= 1 (d = 1 iff s = 0). Canonical, so == is equality of reals."""

    __slots__ = ("r", "s", "d")

    def __init__(self, r, s=Fr(0), d=1):
        r, s = Fr(r), Fr(s)
        if s == 0:
            d = 1
        self.r, self.s, self.d = r, s, d

    def key(self):
        return (self.r, self.s, self.d)

    def __eq__(self, o):
        return self.key() == o.key()

    def __hash__(self):
        return hash(self.key())

    def arb(self):
        x = flint.arb(self.r.numerator) / self.r.denominator
        if self.s:
            x += flint.arb(self.s.numerator) / self.s.denominator * flint.arb(self.d).sqrt()
        return x

    def sym(self):
        return sp.Rational(self.r.numerator, self.r.denominator) + \
            sp.Rational(self.s.numerator, self.s.denominator) * sp.sqrt(self.d)

    def __repr__(self):
        if not self.s:
            return str(self.r)
        return f"{self.r}{'+' if self.s > 0 else '-'}{abs(self.s)}*sqrt({self.d})"


def squarefree_split(n):
    """n = f^2 · d with d squarefree."""
    f, d, p = 1, 1, 2
    m = n
    while p * p <= m:
        while m % (p * p) == 0:
            m //= p * p
            f *= p
        p += 1
    return f, m


def roots_qf(coeffs):
    """Exact real roots of an irreducible rational polynomial of degree 1 or 2 (coeffs high -> low)."""
    if len(coeffs) == 2:
        a, b = coeffs
        return [QF(-b / a)]
    a, b, c = coeffs
    disc = b * b - 4 * a * c
    assert disc > 0, "non-real or repeated root"
    num, den = disc.numerator * disc.denominator, disc.denominator        # sqrt(n/d) = sqrt(n d)/d
    f, dd = squarefree_split(num)
    assert dd > 1, "a degree-2 factor irreducible over Q has an irrational discriminant root"
    s = Fr(f, den) / (2 * a)
    return [QF(-b / (2 * a), s, dd), QF(-b / (2 * a), -s, dd)]


def fm(X):
    return flint.fmpq_mat([[flint.fmpq(int(v.numerator), int(v.denominator)) for v in row] for row in X])


def polyval_mat(coeffs, Bm, n):
    """Horner: sum coeffs[i] B^(deg-i) over Q (coeffs high -> low, Fractions)."""
    R = flint.fmpq_mat(n, n)
    I = flint.fmpq_mat([[1 if i == j else 0 for j in range(n)] for i in range(n)])
    for cf in coeffs:
        R = R * Bm + I * flint.fmpq(cf.numerator, cf.denominator)
    return R


xs = sp.Symbol("x")
WK = {k: [m for m in range(N) if pc[m] == k] for k in range(7)}


def block(A, k):
    """Compression of Abar_D to Walsh block k in the orthonormal Walsh basis W_k/8 (exact rationals)."""
    Wk = W[:, WK[k]]
    M = (Wk.T @ A @ Wk).astype(object)
    return [[Fr(int(v), 64 * 240) for v in row] for row in M]


def charpoly(Bq):
    cp = fm(Bq).charpoly()
    return tuple(Fr(int(c.p), int(c.q)) for c in reversed(cp.coeffs()))     # high -> low


CARRIERS = {6: [("parity", w63)], 2: [("P5", S5[:, j]) for j in range(S5.shape[1])],
            3: [("P3", S3[:, j]) for j in range(S3.shape[1])]}


def lines_of(D):
    """Exact line data of K_c on class D: {(h, lam): {'mult', 'blocks', 'obs'}} merged across Walsh blocks."""
    A = A240(D)
    out = {}
    for k in range(7):
        Bq = block(A, k)
        n = comb(6, k)
        cp = charpoly(Bq)
        P = sp.Poly([sp.Rational(c.numerator, c.denominator) for c in cp], xs)
        _, facs = sp.factor_list(P)
        fl = []
        for f, e in facs:
            co = [Fr(int(sp.Rational(c).p), int(sp.Rational(c).q)) for c in sp.Poly(f, xs).all_coeffs()]
            lead = co[0]
            co = [c / lead for c in co]
            assert len(co) - 1 <= 2, f"degree > 2 factor on Walsh {k}"
            fl.append((co, e))
        Bm = fm(Bq)
        for i, (co, e) in enumerate(fl):
            # observed by a carrier in this block iff g_i(B) v != 0, g_i = product of the other distinct factors
            seen = set()
            for name, v in CARRIERS.get(k, []):
                cv = fm([[Fr(int(x), 64)] for x in (W[:, WK[k]].T @ v)])
                G = cv
                for j, (co2, _) in enumerate(fl):
                    if j != i:
                        G = polyval_mat(co2, Bm, n) * G
                if any(G[r, 0] != 0 for r in range(n)):
                    seen.add(name)
            for lam in roots_qf(co):
                key = (HK[k], lam)
                rec = out.setdefault(key, {"mult": 0, "blocks": set(), "obs": set()})
                rec["mult"] += e
                rec["blocks"].add(k)
                rec["obs"] |= seen
    assert sum(r["mult"] for r in out.values()) == 64
    return out


def block_charpolys(D):
    A = A240(D)
    return tuple(charpoly(block(A, k)) for k in range(7))


def census(L):
    keys = sorted(L, key=lambda t: (t[0], float(t[1].arb().mid())))
    cross = []                                    # (c*, i, j, type)
    prop = []
    for a in range(len(keys)):
        for b in range(a + 1, len(keys)):
            (h1, l1), (h2, l2) = keys[a], keys[b]
            o = int(bool(L[keys[a]]["obs"])) + int(bool(L[keys[b]]["obs"]))
            # proportionality h1 l2 == h2 l1, exactly (1, sqrt(d1), sqrt(d2) independent over Q when d1 != d2 > 1)
            # (the constant history (0, 0) is the zero line: no ratio is defined with it, so it is left out)
            lhs = QF(h1 * l2.r, h1 * l2.s, l2.d)
            rhs = QF(h2 * l1.r, h2 * l1.s, l1.d)
            if lhs == rhs and (0, QF(0)) not in (keys[a], keys[b]):
                prop.append((keys[a], keys[b]))
            if l1 == l2 or h1 == h2:
                continue                          # parallel, or crossing only at c = 0
            den = (l1.arb() - l2.arb())
            assert not den.contains(0), "slope difference not separated from 0"
            cst = flint.arb(h2 - h1) / den
            assert not cst.contains(0)
            if cst > 0:
                expr = sp.Integer(h2 - h1) / (l1.sym() - l2.sym())
                cross.append((cst, expr, keys[a], keys[b], o))
    # distinct values: separate by arb balls, confirm overlaps exactly
    cross.sort(key=lambda t: float(t[0].mid()))
    groups = []
    for t in cross:
        if groups and groups[-1][0][0].overlaps(t[0]):
            if sp.minimal_polynomial(groups[-1][0][1] - t[1], xs) == xs:     # exact: the difference is 0
                groups[-1].append(t)
                continue
            raise AssertionError("overlapping but unequal crossing balls: raise the precision")
        groups.append([t])
    return keys, cross, groups, prop


def fmt_line(key):
    return f"({key[0]}, {key[1]})"


# ------------------------------------------------------------------------------------------------ Part C
print("Part C: the exact line and crossing census on the base B = {1, 3, 5, X}")
EXPECT_KINK = {"1": Fr(48), "3": Fr(120), "5": None, "X": Fr(48)}
NAMED = {"1": [(Fr(40, 3), "Q85 dark-quartet wall"), (Fr(48), "gap wall = (Sigma) value")],
         "3": [(Fr(120), "first gap kink (quartet crossing)")], "5": [], "X": [(Fr(48), "gap wall = (Sigma) value")]}
SUMMARY = {}
for b in ["1", "3", "5", "X"]:
    t1 = time.time()
    cps = {block_charpolys(D) for D in ORB[b]}
    check(len(cps) == 1, f"orbit {b}: the seven Walsh-block characteristic polynomials of Abar_D are constant on the orbit")
    D = ORB[b][0]
    L = lines_of(D)
    keys, cross, groups, prop = census(L)
    obs = [k for k in keys if L[k]["obs"]]
    zero = [k for k in keys if k[1] == QF(0)]
    neg = [k for k in keys if k[1].arb() < 0]
    check(not neg and zero == [(0, QF(0))], f"orbit {b}: every slope lam >= 0; the only zero-slope line is the constant "
          f"history (0, 0) [(M1): every other line strictly increases]")
    typ = Counter(t[4] for t in cross)
    gtyp = Counter(max(t[4] for t in g) for g in groups)
    kinkc = [k[0] / (1 - k[1].r) for k in keys if k[0] > 0 and k[1].s == 0 and k[1].r < 1]
    kinki = [k for k in keys if k[0] > 0 and k[1].arb() < 1 and k[1].s != 0]
    kink = min(kinkc) if kinkc else None
    check(not kinki and kink == EXPECT_KINK[b], f"orbit {b}: first gap kink min_(lam<1) h/(1-lam) = {kink} "
          f"(reproduces s2.gate_a_sigma_principles)")
    for cv, what in NAMED[b]:
        hit = [g for g in groups if g[0][1].is_Rational and sp.Rational(cv.numerator, cv.denominator) == g[0][1]]
        check(len(hit) == 1, f"orbit {b}: the record's c = {cv} ({what}) is a crossing value of K_c")
    par = [t for t in cross if (0, QF(1)) in (t[2], t[3])]
    print(f"     orbit {b} (D = {D}, {time.time() - t1:.1f} s): {len(keys)} distinct lines, {len(obs)} observed;"
          f" {len(cross)} crossing pairs at c > 0 (obs-obs {typ[2]}, obs-dark {typ[1]}, dark-dark {typ[0]}),"
          f" {len(groups)} distinct crossing values; proportional pairs {len(prop)}")
    print("       observed lines: " + ", ".join(f"{fmt_line(k)} x{L[k]['mult']} {sorted(L[k]['obs'])}" for k in obs))
    print("       parity-line crossings: " + (", ".join(f"c = {t[1]} with {fmt_line(t[3] if t[2] == (0, QF(1)) else t[2])}"
                                                    for t in par) or "none"))
    if prop:
        print("       proportional pairs: " + "; ".join(f"{fmt_line(p)} ~ {fmt_line(q)}" for p, q in prop))
    for g in groups:
        if len(g) > 1:
            print(f"       coincident crossings at c = {sp.radsimp(g[0][1])}: "
                  + "; ".join(f"{fmt_line(t[2])} x {fmt_line(t[3])} (type {t[4]})" for t in g))
    SUMMARY[b] = dict(lines=len(keys), obs=len(obs), pairs=len(cross), typ=typ, vals=len(groups), gtyp=gtyp,
                      prop=len(prop), par=len(par), L=L, keys=keys, cross=cross, groups=groups, propl=prop)

S1 = SUMMARY["1"]
od1 = [t for t in S1["cross"] if t[4] == 1]
od1_distinct = all(not a[0].overlaps(b[0]) for i, a in enumerate(od1) for b in od1[i + 1:])
check(S1["lines"] == 18 and S1["pairs"] == 38 and S1["typ"][2] == 0 and S1["typ"][1] == 14 and S1["typ"][0] == 24
      and od1_distinct, "bridge orbit: 18 lines and 38 crossing pairs at c > 0: obs-obs 0, obs-dark 14 (at 14 distinct "
      "values), dark-dark 24 (reproduces s2.gate_a_c_structure Classification 4 independently)")
co1 = [g for g in S1["groups"] if len(g) > 1]
check(S1["vals"] == 36 and len(co1) == 2 and all(len(g) == 2 and sorted(t[4] for t in g) == [0, 1] for g in co1)
      and {sp.radsimp(g[0][1]) for g in co1} == {sp.radsimp(sp.Integer(6) / (sp.Rational(1, 2) + e * sp.sqrt(5) / 15))
                                                  for e in (1, -1)},
      "bridge orbit: the 38 pairs fall on 36 distinct values. Exactly two observed-dark walls, P5 x (10, 11/6 +- sqrt5/15)"
      " at c = 6/(1/2 +- sqrt5/15), coincide with a dark-dark crossing (10, 7/6 +- sqrt5/15) x (16, 2/3): same intercepts "
      "10, 16, and each line of one pair is its partner in the other shifted in slope by 2/3, so the slope difference "
      "1/2 +- sqrt5/15 is shared (nit on c_structure's '38 values': 38 pairs, 36 values)")
L1 = S1["L"]
check([tuple(map(fmt_line, p)) for p in S1["propl"]] == [("(16, 6/5)", "(18, 27/20)"), ("(16, 22/15)", "(18, 33/20)")]
      and all(L1[p[0]]["blocks"] == {4} and not L1[p[0]]["obs"] for p in S1["propl"]),
      "bridge orbit: exactly two proportional pairs, P3- = (9/8)(16 + 6c/5) and P3+ = (9/8)(16 + 22c/15): each P3 line "
      "is 9/8 times a dark Walsh-4 line (slope/intercept 3/40 and 11/120; P5's is 1/12, their mean: s3's 4p = 9a)")
EXP = {"3": (18, 36, (2, 13, 21), 36), "5": (16, 27, (2, 11, 14), 27), "X": (18, 43, (1, 14, 28), 39)}
for b, (nl, npair, (oo, od, dd), nv) in EXP.items():
    s = SUMMARY[b]
    check((s["lines"], s["pairs"], (s["typ"][2], s["typ"][1], s["typ"][0]), s["vals"], s["prop"]) == (nl, npair, (oo, od, dd), nv, 0),
          f"orbit {b}: {nl} lines, {npair} crossing pairs (obs-obs {oo}, obs-dark {od}, dark-dark {dd}) at {nv} distinct "
          f"values, no proportional pair")
OO = {"3": [40 / (12 + sp.sqrt(37)), 40 / (12 - sp.sqrt(37))], "5": [120 / (56 + 3 * sp.sqrt(37)), 120 / (56 - 3 * sp.sqrt(37))],
      "X": [120 / (4 + 3 * sp.sqrt(29))]}
for b, vals in OO.items():
    got = [t[1] for t in SUMMARY[b]["cross"] if t[4] == 2]
    ok = len(got) == len(vals) and all(any(sp.minimal_polynomial(g - v, xs) == xs for g in got) for v in vals)
    check(ok, f"orbit {b}: the observed-observed crossings are exactly P5 = P3+- at {vals} (s2.gate_a_c_fibre's "
          f"source-carrying collisions, reproduced)")
check({k for k in S1["keys"] if L1[k]["obs"]} == {(0, QF(1)), (16, QF(Fr(4, 3))), (18, QF(Fr(33, 20))), (18, QF(Fr(27, 20)))},
      "bridge orbit: the observed lines are parity (0, 1), P5 (16, 4/3), P3+ (18, 33/20), P3- (18, 27/20), i.e. s3's "
      "tuple a = 4/3, mu+- = roots of mu^2 - 3mu + 891/400")
par1 = [t for t in S1["cross"] if (0, QF(1)) in (t[2], t[3])]
check(len(par1) == 1 and par1[0][1] == 48 and (16, QF(Fr(2, 3))) in (par1[0][2], par1[0][3]),
      "bridge orbit: the parity line meets exactly one line, the Walsh-4 bottom (16, 2/3), at c = 48")
if NEG:
    check(S1["typ"][2] > 0, "NEGATIVE CONTROL: an observed-observed crossing exists on the bridge orbit (false)")
check(sum(SUMMARY[b]["prop"] for b in SUMMARY) == 2 and SUMMARY["1"]["prop"] == 2,
      "(M2) on B the only proportional pairs of non-zero lines are the two bridge-orbit pairs (constant ratio 9/8). Every "
      "other ratio of two poles is a Moebius function of c with derivative sign sign(lam h' - lam' h) != 0, strictly "
      "monotone: an extremal or stationary single-ratio principle selects no isolated c in (0, oo) on any base orbit")
print("     census table (lines / observed / crossing values / obs-obs, obs-dark, dark-dark):")
for b, s in SUMMARY.items():
    print(f"       orbit {b}: {s['lines']} / {s['obs']} / {s['vals']} / {s['typ'][2]}, {s['typ'][1]}, {s['typ'][0]}")
for b in ["3", "5", "X"]:
    s = SUMMARY[b]
    print(f"     orbit {b}: observed-line crossings (c, observed line, partner):")
    for t in s["cross"]:
        if t[4] >= 1:
            o, p = (t[2], t[3]) if s["L"][t[2]]["obs"] else (t[3], t[2])
            print(f"        c = {sp.nsimplify(t[1]) if t[1].is_Rational else sp.radsimp(t[1])} ~ {float(t[0].mid()):.6g}:"
                  f" {fmt_line(o)} {sorted(s['L'][o]['obs'])} with {fmt_line(p)} x{s['L'][p]['mult']}"
                  f" W{sorted(s['L'][p]['blocks'])}{' (observed)' if s['L'][p]['obs'] else ''}")

if DEV:
    print(f"DEV stop before Part D: {NCHK} checks, {time.time() - T0:.1f} s (exit 2, not a pass)")
    sys.exit(2)

# ------------------------------------------------------------------------------------------------ Part D
print("Part D: the four constituent certificates, executed unmodified")
CONST = [("s2.gate_a_c_structure", "2026-12-06_s2_gate_a_c_structure", 58),
         ("s2.gate_a_dark_line_types", "2026-12-06_s2_gate_a_dark_line_types", 44),
         ("s2.gate_a_sigma_principles", "2026-12-06_s2_gate_a_sigma_principles", 44),
         ("s2.gate_a_soft_lines_hecke", "2026-12-07_s2_gate_a_soft_lines_hecke", 55)]
for cid, folder, nexp in CONST:
    t1 = time.time()
    r = subprocess.run([sys.executable, "certificate.py"], cwd=RES / folder, capture_output=True, text=True, timeout=200)
    nok = sum(1 for ln in r.stdout.splitlines() if ln.startswith("  ok"))
    check(r.returncode == 0 and nok == nexp and "FAIL" not in r.stdout,
          f"{cid}: exit {r.returncode}, {nok} checks passed (recorded {nexp}), {time.time() - t1:.1f} s")

print(f"ALL {NCHK} CHECKS PASSED in {time.time() - T0:.1f} s: the consolidated c obstruction (Parts B-D) holds exactly.")
