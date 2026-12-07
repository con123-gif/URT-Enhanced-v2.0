#!/usr/bin/env python3
"""s1 · P1.4g · OBSTRUCTION + LEMMA certificate: charge-conjugation-real points of PC_4 & C11-Q60 with d/c != 6.

System.  The 9 polynomials below are copied verbatim from P1.4f's namespace (check s1.hopf_fibre_star_c3): PC_4 = P1.4e's
6 quadrics on the channels k = +4 (PC4_0..2) and k = -4 (PC4_3..5), and the C11-Q60 Gram coefficients a, b, s of P1.4f
Part J (Gram_count(T)|_H8 = a P3 + b P5 + s S).  They are complexified: conj(lambda_n) is written lambda_{-n} and
conj(mu_n) is written mu_{-n}.  Variables l2, ln2 (= lambda_{-2}), l4, ln4, m2, mn2, m4, mn4; z = zeta_10 = exp(i pi/5).
C (charge conjugation: the lift sends real face functions to real functions): lambda_{-n} = conj lambda_n, mu_{-n} = conj mu_n.
C11-Q60 <=> a = b = d/c and s = 0 (P1.4f Part J), so at a C point with a = b > 0, s = 0 the 2I metric is c = d/a.

Parts
  0  (only with --anchor) re-execute P1.4f's certificate and check that the 9 embedded polynomials equal its PC4, a, b, s.
  A  exact symmetries over Q(zeta_10): sigma (n <-> -n, z -> z^9) maps PC4_i to PC4_{i+3} and fixes a, b, s; the fibre
     Z5 (lambda_n, mu_n -> zeta^{n} lambda_n, zeta^{n} mu_n) multiplies PC4_0..2 by zeta^4, PC4_3..5 by zeta^6 and fixes a, b, s.
     Hence on the C slice PC4_3..5 = conj(PC4_0..2) and a, b, s are real, so the square real system
     G = (Re PC4_0, Im PC4_0, Re PC4_1, Im PC4_1, Re PC4_2, Im PC4_2, a - b, s) in x = (Re, Im of l2, l4, m2, m4)
     has exactly the C points of PC_4 & {a - b, s} as its zeros, and its zero set is Z5-stable.
  B  Krawczyk (interval Newton, python-flint arb, 256 bits) at 14 hard-coded approximate points: each box (radius 1e-40)
     contains exactly one zero of G.  Rigorous existence and uniqueness; no floating-point claim is used.
  C  the value a = d/c at each certified zero (enclosures): 2 orbits at 3.7726..., 8 at 6, 2 at 9.4115..., 2 at 50.4157...;
     a > 0 everywhere and a != 6 certified at 6 of them.
  D  of the 8 orbits at a = 6, 4 contain the exact P1.4e pullbacks R_gF'P_h (box containment) and 4 are disjoint from every
     pullback orbit (charge-0 invariants separated).  The 14 orbits are pairwise distinct.
No fitted or measured input, no random matrix (the 14 start points are fixed numbers from a sandbox census).
delta* and delta_cl do not enter.  Exits non-zero on any failure.
"""
import argparse
import contextlib
import io
import runpy
import sys
import time
from fractions import Fraction
from pathlib import Path

import flint
import sympy as sp

T0 = time.time()
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
P14F = ROOT / "claude_team/results/2026-12-07_s1_hopf_fibre_star_c3/certificate.py"
NCHK = 0
FAILS = []


def check(cond, msg):
    global NCHK
    NCHK += 1
    print(("  ok    " if cond else "  FAIL  ") + msg, flush=True)
    if not cond:
        FAILS.append(msg)


POLYS = {
    "PC4_0": "-2*l2**2*z**3/5 + 2*l2**2*z**2/5 + l2**2/5 + 4*l2*m2*z**2 - 4*l2*m2*z + 2*l2*m2 - l4 + 2*ln2*ln4*z**3/5 - 2*ln2*ln4*z**2/5 + 4*ln2*ln4/5 + 2*ln2*mn4*z**3 + 2*ln2*mn4*z**2 - 2*ln4*mn2*z**3 + 6*ln4*mn2*z**2 - 8*ln4*mn2*z + 4*ln4*mn2 + 10*m2**2*z**3 - 10*m2**2*z**2 + 5*m2**2 + 6*m4*z**2 - 6*m4*z + 3*m4 - 10*mn2*mn4*z**3 + 10*mn2*mn4*z**2",
    "PC4_1": "2*l2**2*z**2 - 2*l2**2*z + l2**2 + 16*l2*m2*z**3 - 16*l2*m2*z**2 + 2*l2*m2 - 6*l4*z**2 + 6*l4*z - 3*l4 + 4*ln2*ln4*z**2 - 4*ln2*ln4*z + 2*ln2*ln4 - 8*ln2*mn4*z**3 + 8*ln2*mn4*z**2 - 6*ln2*mn4 - 8*ln4*mn2*z**3 + 8*ln4*mn2*z**2 - 6*ln4*mn2 - 30*m2**2*z**2 + 30*m2**2*z - 15*m2**2 - 15*m4 - 60*mn2*mn4*z**2 + 60*mn2*mn4*z - 30*mn2*mn4",
    "PC4_2": "10*l2**2*z**3 - 10*l2**2*z**2 + 5*l2**2 - 60*l2*m2*z**2 + 60*l2*m2*z - 30*l2*m2 - 5*l4 - 10*ln2*ln4*z**3 + 10*ln2*ln4*z**2 + 30*ln2*mn4*z**3 - 90*ln2*mn4*z**2 + 120*ln2*mn4*z - 60*ln2*mn4 - 30*ln4*mn2*z**3 - 30*ln4*mn2*z**2 - 90*m2**2*z**3 + 90*m2**2*z**2 + 45*m2**2 + 30*m4*z**2 - 30*m4*z + 15*m4 + 90*mn2*mn4*z**3 - 90*mn2*mn4*z**2 + 180*mn2*mn4",
    "PC4_3": "2*l2*l4*z**3/5 - 2*l2*l4*z**2/5 + 4*l2*l4/5 - 2*l2*m4*z**3 - 2*l2*m4*z**2 + 2*l4*m2*z**3 - 6*l4*m2*z**2 + 8*l4*m2*z - 4*l4*m2 - 2*ln2**2*z**3/5 + 2*ln2**2*z**2/5 + ln2**2/5 - 4*ln2*mn2*z**2 + 4*ln2*mn2*z - 2*ln2*mn2 - ln4 - 10*m2*m4*z**3 + 10*m2*m4*z**2 + 10*mn2**2*z**3 - 10*mn2**2*z**2 + 5*mn2**2 - 6*mn4*z**2 + 6*mn4*z - 3*mn4",
    "PC4_4": "-4*l2*l4*z**2 + 4*l2*l4*z - 2*l2*l4 - 8*l2*m4*z**3 + 8*l2*m4*z**2 - 6*l2*m4 - 8*l4*m2*z**3 + 8*l4*m2*z**2 - 6*l4*m2 - 2*ln2**2*z**2 + 2*ln2**2*z - ln2**2 + 16*ln2*mn2*z**3 - 16*ln2*mn2*z**2 + 2*ln2*mn2 + 6*ln4*z**2 - 6*ln4*z + 3*ln4 + 60*m2*m4*z**2 - 60*m2*m4*z + 30*m2*m4 + 30*mn2**2*z**2 - 30*mn2**2*z + 15*mn2**2 - 15*mn4",
    "PC4_5": "-10*l2*l4*z**3 + 10*l2*l4*z**2 - 30*l2*m4*z**3 + 90*l2*m4*z**2 - 120*l2*m4*z + 60*l2*m4 + 30*l4*m2*z**3 + 30*l4*m2*z**2 + 10*ln2**2*z**3 - 10*ln2**2*z**2 + 5*ln2**2 + 60*ln2*mn2*z**2 - 60*ln2*mn2*z + 30*ln2*mn2 - 5*ln4 + 90*m2*m4*z**3 - 90*m2*m4*z**2 + 180*m2*m4 - 90*mn2**2*z**3 + 90*mn2**2*z**2 + 45*mn2**2 - 30*mn4*z**2 + 30*mn4*z - 15*mn4",
    "A": "-6*l2*ln2*z**3/5 + 6*l2*ln2*z**2/5 + 18*l2*ln2/5 - 6*l2*mn2*z**3 + 6*l2*mn2*z**2 - 12*l2*mn2*z + 6*l2*mn2 + 6*l4*ln4*z**3/5 - 6*l4*ln4*z**2/5 + 12*l4*ln4/5 + 6*l4*mn4*z**3 + 6*l4*mn4*z**2 + 6*ln2*m2*z**3 - 6*ln2*m2*z**2 + 12*ln2*m2*z - 6*ln2*m2 - 6*ln4*m4*z**3 - 6*ln4*m4*z**2 + 30*m2*mn2*z**3 - 30*m2*mn2*z**2 + 30*m2*mn2 - 30*m4*mn4*z**3 + 30*m4*mn4*z**2 + 60*m4*mn4",
    "B": "2*l2*ln2*z**3 - 2*l2*ln2*z**2 + 2*l2*ln2 - 6*l2*mn2*z**3 + 6*l2*mn2*z**2 - 12*l2*mn2*z + 6*l2*mn2 - 2*l4*ln4*z**3 + 2*l4*ln4*z**2 + 4*l4*ln4 + 6*l4*mn4*z**3 + 6*l4*mn4*z**2 + 6*ln2*m2*z**3 - 6*ln2*m2*z**2 + 12*ln2*m2*z - 6*ln2*m2 - 6*ln4*m4*z**3 - 6*ln4*m4*z**2 - 18*m2*mn2*z**3 + 18*m2*mn2*z**2 + 54*m2*mn2 + 18*m4*mn4*z**3 - 18*m4*mn4*z**2 + 36*m4*mn4",
    "S": "8*l2*mn2*z**3/5 - 8*l2*mn2*z**2/5 - 4*l2*mn2/5 - 8*l4*mn4*z**3/5 + 8*l4*mn4*z**2/5 + 4*l4*mn4/5 + 8*ln2*m2*z**3/5 - 8*ln2*m2*z**2/5 - 4*ln2*m2/5 - 8*ln4*m4*z**3/5 + 8*ln4*m4*z**2/5 + 4*ln4*m4/5",
}
VARS = sp.symbols("l2 ln2 l4 ln4 m2 mn2 m4 mn4")
l2, ln2, l4, ln4, m2, mn2, m4, mn4 = VARS
z = sp.Symbol("z")
CHG = dict(zip(VARS, (2, -2, 4, -4, 2, -2, 4, -4)))
LOC = {str(v): v for v in VARS}
LOC["z"] = z
P = {k: sp.expand(sp.sympify(v, locals=LOC)) for k, v in POLYS.items()}
PHI = sp.Poly(z**4 - z**3 + z**2 - z + 1, z)


def red(e):
    """Reduce mod the 10th cyclotomic polynomial in z (exact)."""
    e = sp.expand(e)
    if e == 0:
        return sp.Integer(0)
    return sp.expand(sp.rem(sp.Poly(e, z), PHI).as_expr())


ap = argparse.ArgumentParser()
ap.add_argument("--anchor", action="store_true", help="also re-execute P1.4f and compare the embedded system")
ARGS, _ = ap.parse_known_args()

# ---------------------------------------------------------------------------------------------- 0. anchor (optional)
if ARGS.anchor:
    print("0  anchor: re-execute P1.4f (s1.hopf_fibre_star_c3) and compare the 9 embedded polynomials exactly")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        C = runpy.run_path(str(P14F), run_name="s1_p14g_anchor")
    E = C["E"]
    LAM, MU = E["LAM"], E["MU"]
    REN = {LAM[2]: l2, LAM[8]: ln2, LAM[4]: l4, LAM[6]: ln4, MU[2]: m2, MU[8]: mn2, MU[4]: m4, MU[6]: mn4, E["zs"]: z}
    COEF = {str(k): v for k, v in C["COEF"].items()}
    SRC = {f"PC4_{i}": E["PC4"][i] for i in range(6)}
    SRC.update(A=COEF["ca"], B=COEF["cb"], S=COEF["cs"])
    check(not C["FAILS"] and C["NCHK"] == 18 and all(red(SRC[k].xreplace(REN) - P[k]) == 0 for k in P),
          f"P1.4f re-executed ({C['NCHK']} checks, {len(C['FAILS'])} failures); its PC4 (6 quadrics) and Part J a, b, s equal "
          f"the 9 embedded polynomials exactly (mod Phi_10)")

# ---------------------------------------------------------------------------------------------- A. exact symmetries
print("A  exact symmetries of the complexified system over Q(zeta_10)")
SW = {l2: ln2, ln2: l2, l4: ln4, ln4: l4, m2: mn2, mn2: m2, m4: mn4, mn4: m4}


def sig(e):
    return red(e.xreplace(SW).xreplace({z: z**9}))


check(all(red(sig(P[f"PC4_{i}"]) - P[f"PC4_{i + 3}"]) == 0 for i in range(3))
      and all(red(sig(P[k]) - P[k]) == 0 for k in ("A", "B", "S")),
      "sigma (lambda_n <-> lambda_{-n}, mu_n <-> mu_{-n}, z -> z^9 = conj z) maps PC4_i to PC4_{i+3} (i = 0, 1, 2) and fixes "
      "a, b, s: on the C slice PC4_{i+3} = conj PC4_i and a, b, s are real")
ROT = {v: z**(CHG[v] % 10) * v for v in VARS}
WANT = {"PC4_0": 4, "PC4_1": 4, "PC4_2": 4, "PC4_3": 6, "PC4_4": 6, "PC4_5": 6, "A": 0, "B": 0, "S": 0}
check(all(red(P[k].xreplace(ROT) - z**q * P[k]) == 0 for k, q in WANT.items()),
      "fibre Z5 (lambda_n, mu_n -> zeta^n lambda_n, zeta^n mu_n): PC4_0..2 pick up zeta^4, PC4_3..5 zeta^6, a, b, s invariant; "
      "it preserves C (conj(zeta^n x) = zeta^{-n} conj x), so the C zero set is Z5-stable, freely (charges 2, 4 have no "
      "Z5-fixed non-zero vector)")
S_FORM = sp.expand(-(sp.Rational(4, 5) * (1 + 2 * (z**2 - z**3)))
                   * (ln2 * m2 + l2 * mn2 - ln4 * m4 - l4 * mn4))
check(red(P["S"] - S_FORM) == 0 and red((1 + 2 * (z**2 - z**3))**2 - 5) == 0,
      "s = -(4/5) r (lambda_{-2} mu_2 + lambda_2 mu_{-2} - lambda_{-4} mu_4 - lambda_4 mu_{-4}) with r = 1 + 2(z^2 - z^3), "
      "r^2 = 5 (r = sqrt 5): on C, s = 0 <=> Re(conj lambda_2 mu_2) = Re(conj lambda_4 mu_4)")

# ---------------------------------------------------------------------------------------------- B. Krawczyk
print("B  Krawczyk interval Newton (python-flint arb, 256 bits) on the real C system G(x) = 0")
flint.ctx.prec = 256
ZA = flint.acb(flint.arb(1) / 5).exp_pi_i()          # rigorous enclosure of exp(i pi / 5)
ZPOW = [ZA**k for k in range(10)]
IU = flint.acb(0, 1)


def compile_poly(e):
    out = []
    pol = sp.Poly(sp.expand(e), *VARS, z)
    for mon, cf in pol.terms():
        q = Fraction(int(sp.Rational(cf).p), int(sp.Rational(cf).q))
        out.append((mon[:8], flint.acb(flint.arb(flint.fmpq(q.numerator, q.denominator))) * ZPOW[mon[8]]))
    return out


def evalp(comp, v):
    s = flint.acb(0)
    for mon, c in comp:
        t = c
        for i, e in enumerate(mon):
            if e:
                t = t * v[i]**e
        s += t
    return s


GPOL = [P["PC4_0"], P["PC4_1"], P["PC4_2"], sp.expand(P["A"] - P["B"]), P["S"]]
GC = [compile_poly(g) for g in GPOL]
DGC = [[compile_poly(sp.diff(g, v)) for v in VARS] for g in GPOL]
AC = compile_poly(P["A"])
BC = compile_poly(P["B"])
PCALL = [compile_poly(P[f"PC4_{i}"]) for i in range(6)]


def tov(x):
    """real coords (Re l2, Im l2, Re l4, Im l4, Re m2, Im m2, Re m4, Im m4) -> the 8 complexified variables on the C slice."""
    v = []
    for p in range(4):
        v += [flint.acb(x[2 * p], x[2 * p + 1]), flint.acb(x[2 * p], -x[2 * p + 1])]
    return v


def Gx(x):
    v = tov(x)
    q = [evalp(c, v) for c in GC]
    return [q[0].real, q[0].imag, q[1].real, q[1].imag, q[2].real, q[2].imag, q[3].real, q[4].real]


def Jx(x):
    v = tov(x)
    rows = []
    for gi in range(5):
        d = [evalp(c, v) for c in DGC[gi]]
        cr = []
        for p in range(4):
            cr += [d[2 * p] + d[2 * p + 1], IU * (d[2 * p] - d[2 * p + 1])]
        rows.append([c.real for c in cr])
        if gi < 3:
            rows.append([c.imag for c in cr])
    order = [0, 1, 2, 3, 4, 5, 6, 7]
    return [rows[i] for i in order]


def mid(a):
    return flint.arb(a.mid())


START = [  # (label, approximate a, x) from sandbox Newton censuses (complexified system; real C slice); not used in any proof
    ("A1", 3.7726744975, [-0.559039193875495, 0.406165749172381, 0.185250043856988, -0.570141010239646, 0.0524774245982106, 0.0722289784498663, 0.00933940572967861, 0.00303455687268316]),
    ("A2", 3.7726744975, [-0.413506888999501, 1.27264334478232, -0.985287643349085, -0.715853375211292, -0.293923876647498, -0.0955016567159025, -0.160993507195694, 0.221588552617398]),
    ("P1", 6.0, [0.309016994374947, 0.951056516295154, -0.809016994374947, 0.587785252292473, 0.0, 0.0, 0.0, 0.0]),
    ("P2", 6.0, [-1.05901699437495, -0.769420884293814, 0.0590169943749449, 0.181635632001341, 0.250000000000002, -0.344095480117792, 0.250000000000001, -0.0812299240582233]),
    ("N1", 6.0, [-0.780633161990957, 0.0352585275389203, -0.20275673868217, -0.640056005018368, 0.117364743434792, 0.123692869007753, 0.00199030014779474, 0.135697555991249]),
    ("N2", 6.0, [0.00698851558272946, -1.6818797260488, -1.11674257077332, 0.728926119401697, 0.417654916195704, -0.050145556278021, 0.120328918559622, 0.304055517146296]),
    ("P3", 6.0, [-1.42705098312485, 0.0, 1.92705098312485, 0.0, 0.0, -0.262865556059567, 0.0, -0.425325404176021]),
    ("N3", 6.0, [-1.59740310300291, 0.52637589112795, 1.33191574109268, -0.0666911954679791, -0.0813712088272609, -0.412709258692924, -0.0813712088272597, -0.316713644358465]),
    ("P4", 6.0, [-0.0590169943749457, -0.181635632001335, 1.05901699437496, -0.769420884293826, -0.250000000000003, 0.0812299240582279, -0.250000000000004, -0.344095480117798]),
    ("N4", 6.0, [-0.207696061057029, -0.753321739753776, -0.212181833073078, -0.636993606211912, -0.153906609350878, -0.0733973054205852, -0.0781508355403191, -0.110951497966589]),
    ("B1", 9.4115593379, [1.2855085005979, 0.0, 0.312773561310878, 0.0, 0.0, 0.492125458255983, 0.0, -0.372210262754853]),
    ("B2", 9.4115593379, [-0.085720458638257, -0.0622795587208171, -0.547555434610952, -1.68520234679296, 0.21417261267399, -0.294783311944556, -0.55564298737791, 0.180539350672776]),
    ("D1", 50.4157661646, [0.728138679228886, -2.24098042584328, 2.01844288655451, 1.46648459743175, 0.163176673847604, 0.0530193152988597, -0.160188084033848, 0.220479982739105]),
    ("D2", 50.4157661646, [-2.68605531794375, 0.0, -6.54656014930401, 0.0, 0.0, -0.374546755968055, 0.0, 1.58633404854283]),
]
RAD = flint.arb(10) ** -40
CERT = {}
for lab, a_approx, x0 in START:
    x = [flint.arb(c) for c in x0]
    for _ in range(6):                                 # Newton refinement at 256 bits (midpoints only; no claim rests on it)
        J = flint.arb_mat(Jx(x))
        g = flint.arb_mat([[c] for c in Gx(x)])
        dx = J.solve(g)
        x = [mid(x[i] - dx[i, 0]) for i in range(8)]
    Jm = flint.arb_mat([[mid(c) for c in row] for row in Jx(x)])
    Yi = Jm.inv()
    Y = flint.arb_mat([[mid(Yi[i, j]) for j in range(8)] for i in range(8)])
    X = [flint.arb(x[i].mid(), RAD) for i in range(8)]
    gx = flint.arb_mat([[c] for c in Gx(x)])
    JX = flint.arb_mat(Jx(X))
    I8 = flint.arb_mat([[1 if i == j else 0 for j in range(8)] for i in range(8)])
    dX = flint.arb_mat([[X[i] - x[i]] for i in range(8)])
    K = flint.arb_mat([[x[i]] for i in range(8)]) - Y * gx + (I8 - Y * JX) * dX
    inside = all((K[i, 0] - x[i]).abs_upper() < RAD for i in range(8))
    v = tov(X)
    av, bv = evalp(AC, v), evalp(BC, v)
    pcs = [evalp(c, v) for c in PCALL]
    CERT[lab] = dict(X=X, x=x, a=av.real, inside=inside, aim=av.imag, ab=(av - bv), pcs=pcs, a_approx=a_approx)
    print(f"        {lab}: Krawczyk K(X) in int(X): {inside}; a = d/c in {av.real.str(12, radius=False)} "
          f"(+- {float(av.real.rad()):.1e})")
check(all(c["inside"] for c in CERT.values()),
      "Krawczyk K(X) lies in the interior of X for all 14 boxes (radius 1e-40): each box holds exactly one real zero of G, "
      "i.e. exactly one C-real lift there satisfying PC_4 (all 6 quadrics, by Part A) and a = b, s = 0")
check(all(all(abs(p).upper() < 1e-30 for p in c["pcs"]) and abs(c["ab"]).upper() < 1e-30 and abs(c["aim"]).upper() < 1e-30
          for c in CERT.values()),
      "sanity on each certified box: all 6 PC_4 quadrics (incl. the conjugate channel -4), a - b and Im a enclose 0")

# ---------------------------------------------------------------------------------------------- C. the values of a = d/c
print("C  the 2I metric at the certified C points: a = d/c")
SIX = flint.arb(6)
NOT6 = [lab for lab, c in CERT.items() if (c["a"] - SIX).abs_lower() > 0]
IS6 = [lab for lab, c in CERT.items() if (c["a"] - SIX).abs_upper() < flint.arb(10) ** -30]
check(sorted(NOT6) == ["A1", "A2", "B1", "B2", "D1", "D2"] and len(IS6) == 8
      and all(c["a"] > 0 for c in CERT.values()),
      "a > 0 at all 14 (so c = d/a is an admissible metric); a = 6 (to 1e-30) at the 8 boxes P1-P4, N1-N4; a != 6 "
      "certified at A1, A2, B1, B2, D1, D2")
for lab in ("A1", "A2", "B1", "B2", "D1", "D2"):
    print(f"        {lab}: d/c = a in [{float(CERT[lab]['a'].lower()):.12f}, {float(CERT[lab]['a'].upper()):.12f}];"
          f" c/d = {1 / float(CERT[lab]['a'].mid()):.12f}")
check(abs(CERT["A1"]["a"] - CERT["A2"]["a"]).upper() < 1e-30 and abs(CERT["B1"]["a"] - CERT["B2"]["a"]).upper() < 1e-30
      and abs(CERT["D1"]["a"] - CERT["D2"]["a"]).upper() < 1e-30
      and (CERT["A1"]["a"] - CERT["B1"]["a"]).abs_lower() > 1 and (CERT["B1"]["a"] - CERT["D1"]["a"]).abs_lower() > 1,
      "three distinct values a != 6 occur, each on two orbits: a(A1) = a(A2) ~ 3.7727, a(B1) = a(B2) ~ 9.4116, "
      "a(D1) = a(D2) ~ 50.4158 (enclosures agree to 1e-30 within each pair)")

# ---------------------------------------------------------------------------------------------- D. orbits vs pullbacks
print("D  Z5-orbits: the 14 are distinct; at a = 6, 4 are the P1.4e pullbacks and 4 are not")
PULL = [  # exact orbit representatives of the 20 pullbacks R_gF'P_h (P1.4e), coordinates (c0, c1, c2, c3) in 1, z, z^2, z^3
    [('1', '0', '1/2', '-1/2'), ('1', '0', '1/2', '-1/2'), ('1/2', '0', '-1/2', '1/2'), ('1/2', '0', '-1/2', '1/2'), ('-1/5', '2/5', '-1/10', '3/10'), ('1/5', '-2/5', '1/10', '-3/10'), ('-1/10', '1/5', '-3/10', '-1/10'), ('1/10', '-1/5', '3/10', '1/10')],
    [('1/2', '-1', '1', '-1/2'), ('-1/2', '1', '-1/2', '0'), ('-1/2', '1/2', '0', '1'), ('0', '-1/2', '-1/2', '-1/2'), ('1/10', '-1/5', '-1/5', '1/10'), ('-1/10', '1/5', '-3/10', '2/5'), ('3/10', '-1/10', '2/5', '-1/5'), ('1/5', '1/10', '1/10', '-3/10')],
    [('-1/2', '0', '-3/2', '3/2'), ('-1/2', '0', '-3/2', '3/2'), ('1', '0', '3/2', '-3/2'), ('1', '0', '3/2', '-3/2'), ('-1/10', '1/5', '-3/10', '-1/10'), ('1/10', '-1/5', '3/10', '1/10'), ('1/5', '-2/5', '1/10', '-3/10'), ('-1/5', '2/5', '-1/10', '3/10')],
    [('-1', '1', '-1', '1'), ('0', '-1', '0', '0'), ('0', '0', '0', '-1'), ('0', '0', '1', '0'), ('0', '0', '0', '0'), ('0', '0', '0', '0'), ('0', '0', '0', '0'), ('0', '0', '0', '0')],
]


def zval(cs):
    return sum((flint.acb(flint.arb(flint.fmpq(*map(int, (Fraction(c).numerator, Fraction(c).denominator))))) * ZPOW[i]
                for i, c in enumerate(cs)), flint.acb(0))


PEX = [[zval(cs) for cs in rep] for rep in PULL]
PSUB = [{v: sum(sp.Rational(c) * z**i for i, c in enumerate(rep[j])) for j, v in enumerate(VARS)} for rep in PULL]
check(all(red(P[k].xreplace(sb)) == 0 for sb in PSUB for k in ("PC4_0", "PC4_1", "PC4_2", "PC4_3", "PC4_4", "PC4_5", "S"))
      and all(red(P["A"].xreplace(sb) - 6) == 0 and red(P["B"].xreplace(sb) - 6) == 0 for sb in PSUB),
      "the 4 embedded pullback representatives satisfy PC_4, s = 0 and a = b = 6 exactly (P1.4e/P1.4f values)")
check(all(red(sb[ln2] - sb[l2].xreplace({z: z**9})) == 0 and red(sb[ln4] - sb[l4].xreplace({z: z**9})) == 0
          and red(sb[mn2] - sb[m2].xreplace({z: z**9})) == 0 and red(sb[mn4] - sb[m4].xreplace({z: z**9})) == 0 for sb in PSUB),
      "the 4 pullback representatives are C-real (lambda_{-n} = conj lambda_n, mu_{-n} = conj mu_n exactly)")


def invariants(v):
    """Z5-invariant (charge-0) polynomials, evaluated on acb values v = (l2, ln2, l4, ln4, m2, mn2, m4, mn4)."""
    q = [v[0] * v[1], v[2] * v[3], v[4] * v[5], v[6] * v[7], v[0] * v[5], v[2] * v[7], v[0] * v[0] * v[3], v[4] * v[4] * v[3]]
    return [w.real for w in q] + [w.imag for w in q]


def invariants_box(X):
    return invariants(tov(X))


def invariants_exact(pe):
    return invariants(pe)


def separated(u, w):
    return any((p - q).abs_lower() > flint.arb(10) ** -20 for p, q in zip(u, w))


INV = {lab: invariants_box(c["X"]) for lab, c in CERT.items()}
PINV = [invariants_exact(pe) for pe in PEX]
labs = list(CERT)
check(all(separated(INV[p], INV[q]) for i, p in enumerate(labs) for q in labs[i + 1:]),
      "the 14 certified zeros lie in 14 distinct Z5-orbits (the charge-0 invariants |lambda_n|^2, |mu_n|^2, lambda_n mu_{-n}, "
      "lambda_2^2 lambda_{-4}, mu_2^2 lambda_{-4} separate every pair): with Part A, at least 70 distinct C-real zeros, all simple (Krawczyk)")


def contains_rot(X, pe):
    for k in range(5):
        if all(abs(flint.acb(X[2 * p], X[2 * p + 1]) - pe[2 * p] * ZPOW[(CHG[VARS[2 * p]] * k) % 10]).upper() < 1e-35
               for p in range(4)):
            return True
    return False


MATCH = {lab: [j for j, pe in enumerate(PEX) if contains_rot(CERT[lab]["X"], pe)] for lab in IS6}
check(sorted(lab for lab in IS6 if len(MATCH[lab]) == 1) == ["P1", "P2", "P3", "P4"]
      and sorted(j for lab in ("P1", "P2", "P3", "P4") for j in MATCH[lab]) == [0, 1, 2, 3],
      "P1-P4 each contain a Z5-translate of exactly one exact pullback representative, and all 4 pullback orbits are hit: "
      "the 20 pullbacks are among the certified C points")
check(all(all(separated(INV[lab], pi) for pi in PINV) for lab in ("N1", "N2", "N3", "N4")),
      "N1-N4 (a = 6) are separated from all 4 pullback orbits by the charge-0 invariants: 20 C-real PC_4 & C11-Q60 lifts with "
      "c = d/6 that are NOT pullbacks (so they violate PC on the +-2 channels, by P1.4e's completeness)")

if __name__ == "__main__":
    print()
    dt = time.time() - T0
    if FAILS:
        print(f"CERTIFICATE FAILED: {len(FAILS)} of {NCHK} checks ({dt:.1f} s)")
        sys.exit(1)
    print(f"OBSTRUCTION + LEMMA CERTIFIED ({NCHK} checks, {dt:.1f} s{', with anchor' if ARGS.anchor else ''}), "
          f"exact symmetries + arb Krawczyk:")
    print("(1) PC_4 & C & C11-Q60 has C-real solutions with d/c = a for a in {6, ~3.7727, ~9.4116, ~50.4158} (enclosures above):")
    print("    PC on the +-4 channels with charge conjugation and the Q60 frame does NOT fix the 2I metric c; c = d/6 needs")
    print("    PC on +-2 as well (P1.4e: PC_all => pullbacks, all c = d/6);")
    print("(2) 14 distinct Z5-orbits (>= 70 simple points); at a = 6, 4 orbits are the 20 pullbacks and 4 orbits (20 lifts)")
    print("    are not; a ~ 3.7727, 9.4116, 50.4158 carry 2 orbits each;")
    print("(3) not claimed: that these are ALL the C points (completeness is the farm job s1-pc4-c11-groebner's question).")
