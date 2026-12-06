"""s2.gate_a_static_mode_orbits (P2.3, the fixed-mode T question).

Question (s2 RESUME HERE, step 1).  The 24-periodic large clock gauge identifies T with zeta T (zeta = e^{2 pi i/24}), so
every clock-mode-symmetric principle sees only mu_24-orbits {zeta^k T} (`s2.gate_a_symmetry_sweep`).  A static source
fixes clock mode 0.  Does the static (mode-0) source response separate the 24 elements of each orbit, for the native
transports T in {I, Q, P_sigma1}, on Q104's A5-averaged law?  Which element does it prefer?

Objects: Q104's averaged form Mbar_T(psi) = I + G_T - cos(psi) O_T - i sin(psi) W_T, Kbar_T(psi) = H + r^2 Mbar_T(psi),
the carrier Gram matrices G_5 (P5, Walsh-2 quartet) and G_3 (P3, Walsh-3 pair), the parity line w63; r = pi/e,
theta = 2 pi/phi^2, psi_m = 2 theta - 2 pi m/24 (Q104's orientation).  Static response of zeta^k T in channel s:
    R_s(k) := tr(G_s Kbar_{zeta^k T}(psi_0)^{-1}) = tr(G_s Kbar_T(psi_{-k})^{-1}),  psi_{-k} = 2 theta + pi k/12.

Part A  Runs the archived Q104 certificate unmodified (808 checks; it re-runs Q82) and takes its exact objects.
Part B  Exact (python-flint, all 8 orbit-1 classes, T = I, Q, P_sigma1): Kbar_T commutes with E_2, E_3; H = 16 on E_2,
        18 on E_3; on E_2, G and O are scalars (g2, o2) and W = 0; on E_3, I + G = m0 (scalar) and X = -cO - isW with
        O^2, W^2 scalar and {O, W} = 0, so X^2 is scalar.  Hence closed forms (Lemma 1):
          R_5 = 4/(16 + r^2(1 + g2 - o2 c)),  R_3 = (4a - r^2 tr(G_3 X))/(a^2 - r^4 X^2),  a = 18 + r^2 m0,
        with tr(G_3 X) = -8c (I), 0 (Q, P_sigma1).  Parity line: m63 = r^2(2 - 2c), r^2, r^2(2 + 2c).
        Per-vector: G_5, G_3 are orthogonal rank-4 projectors on orthogonal carriers, G_3 O G_3 = (tr(G_3 O)/4) G_3 and
        G_3 W G_3 = 0, so every real source b = b_3 + b_5 has <b, Kbar^-1 b> = |b_3|^2 R_3/4 + |b_5|^2 R_5/4.
        Float64 cross-check of the closed forms against direct 64x64 inverses at all 24 orbit elements (D0).
Part C  Exact: reality lemma (real T, real source: R(psi) = R(-psi)); phase lemma (the 24 cos(psi_{-k}) are pairwise
        distinct; sin^2(psi_{-k}) ties exactly k ~ k+12), from 107/48 < sqrt5 < 9/4 and the irrationality of sqrt5.
Part D  Rigorous (arb): the order of the 24 static responses per channel and T, argmax/argmin sets, ties.
Part E  Rigorous (arb): the total R_3 + lam R_5, lam = Delta^2 |h5|^2/|h3|^2: argmax path in lam, and with the
        archived Delta = 3/20 - 80 pi/(1053 phi) the switch points in the source direction |h5|/|h3|.
Part F  Parity line: mode-0 parity mass of zeta^k T separates the orbit for I and P_sigma1, ties it for Q.

`--negative-control` adds the false claim "the static P5 response is maximal at the real T (k = 0)" and exits 1.
"""
from __future__ import annotations

import math
import os
import runpy
import sys
import time
from contextlib import redirect_stdout
from fractions import Fraction as Fr
from io import StringIO

import numpy as np
import sympy as sp
from flint import arb, ctx, fmpz_mat

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
NEG = "--negative-control" in sys.argv
N, NT = 64, 24
CHECKS = [0]


def check(cond, msg):
    CHECKS[0] += 1
    if not cond:
        print(f"FAIL: {msg}", flush=True)
        sys.exit(1)


def say(msg):
    print(msg, flush=True)


T0 = time.time()
# ===================================================================== Part A: archived Q104, unmodified
say("Part A - archived Q104 certificate executed unmodified")
cwd, argv = os.getcwd(), sys.argv[:]
os.chdir(ROOT)
sys.path.insert(0, ROOT)
buf = StringIO()
try:
    sys.argv = ["research_archive/2026-11-15_q104_clock_transport/Q104_CLOCK_TRANSPORT.py"]
    with redirect_stdout(buf):
        try:
            NS = runpy.run_path(os.path.join(ROOT, sys.argv[0]), run_name="__main__")
        except SystemExit as e:
            check(False, f"Q104 exited with {e.code}: {buf.getvalue()[-400:]}")
finally:
    os.chdir(cwd)
    sys.argv = argv
tail = buf.getvalue().strip().splitlines()[-1]
check("all 808 checks passed" in tail, "Q104 reports all 808 checks passed")
say(f"  Q104: {tail} ({time.time() - T0:.1f} s)")


def Z(a):
    a = np.asarray(a, dtype=object)
    return fmpz_mat(a.shape[0], a.shape[1], [int(x) for x in a.ravel()])


def TR(X):
    return sum(int(X[i, i]) for i in range(X.nrows()))


def scalar_on(X, Ek):
    """X Ek = q Ek for a rational q?  Returns q or None (Ek = 960 E_k, integer)."""
    Y = X * Ek
    for i in range(N):
        for j in range(N):
            if Ek[i, j] != 0:
                q = Fr(int(Y[i, j]), int(Ek[i, j]))
                return q if Y * q.denominator == Ek * q.numerator else None
    return None


E = {k: Z(NS["E"][k]) for k in (2, 3, 4)}                       # 960 E_k
G3n, G5n, dG = Z(NS["G3n"]), Z(NS["G5n"]), int(NS["dG"])
HB, Q2, P = Z(NS["HB"]), Z(NS["Q2"]), Z(NS["P"])
I64 = Z(np.eye(N, dtype=np.int64).astype(object))
w63 = Z(np.array(NS["w63"], dtype=object).reshape(N, 1))
orbit1 = list(NS["orbit1"])
twirl = NS["twirl"]


def tw(X, D):                                                       # 60 Reynolds[X] (exact)
    return Z(twirl(np.array(X.tolist(), dtype=object), D))


# ===================================================================== Part B: exact block structure
say("Part B - exact block structure of Kbar_T on the source carriers (all 8 orbit-1 classes)")
check(len(orbit1) == 8, "orbit 1 has 8 classes")
check(HB * E[2] == 16 * E[2] and HB * E[3] == 18 * E[3], "H = 16 on E_2 (P5 quartet), H = 18 on E_3 (P3 pair)")
check(E[2] * G5n == 960 * G5n and G5n * E[2] == 960 * G5n, "G_5 = E_2 G_5 E_2")
check(E[3] * G3n == 960 * G3n and G3n * E[3] == 960 * G3n, "G_3 = E_3 G_3 E_3")
check(Fr(TR(G5n), dG) == 4 and Fr(TR(G3n), dG) == 4, "tr G_5 = tr G_3 = 4 (source weights 4 and 2 + 2)")
check(G5n.transpose() == G5n and G3n.transpose() == G3n, "G_5, G_3 symmetric")
check(G5n * G5n == G5n * dG and G3n * G3n == G3n * dG, "G_5, G_3 are rank-4 orthogonal projectors (U_h isometric)")
check((G3n * E[2]).is_zero() and (G5n * E[3]).is_zero(), "P3 and P5 carriers orthogonal: no cross term in <b, Kbar^-1 b>")
TRANSPORTS = (("I", I64, 1), ("Q", Q2, 2), ("P_sigma1", P, 1))      # integer matrix = s * T
EXPECT = {  # g2, o2 on E_2;  m0 = (I+G)|E_3;  O^2, W^2 on E_3;  tr(G_3 O);  parity (G, O, W) eigenvalues on w63
    "I": dict(g2=Fr(1), o2=Fr(2), m0=Fr(2), O2=Fr(4), W2=Fr(0), trG3O=Fr(8), par=(1, 2, 0)),
    "Q": dict(g2=Fr(2, 3), o2=Fr(1, 3), m0=Fr(3, 2), O2=Fr(9, 400), W2=Fr(-1, 16), trG3O=Fr(0), par=(0, 0, 0)),
    "P_sigma1": dict(g2=Fr(1), o2=Fr(1, 2), m0=Fr(2), O2=Fr(0), W2=Fr(-1, 4), trG3O=Fr(0), par=(1, -2, 0)),
}
FLOAT_MATS = {}
for name, T2, s in TRANSPORTS:
    ex = EXPECT[name]
    for D in orbit1:
        G, O, W = tw(T2.transpose() * T2, D), tw(T2 + T2.transpose(), D), tw(T2 - T2.transpose(), D)
        # true G_T = G/(60 s^2), O_T = O/(60 s), W_T = W/(60 s)
        check(G.transpose() == G and O.transpose() == O and W.transpose() == -W,
              f"{name} {D}: G, O symmetric, W antisymmetric (real)")
        for k in (2, 3):
            check(G * E[k] == E[k] * G and O * E[k] == E[k] * O and W * E[k] == E[k] * W,
                  f"{name} {D}: G, O, W commute with E_{k}")
        g2, o2 = scalar_on(G, E[2]), scalar_on(O, E[2])
        check(g2 is not None and g2 / (60 * s * s) == ex["g2"], f"{name} {D}: G = {ex['g2']} on E_2")
        check(o2 is not None and o2 / (60 * s) == ex["o2"], f"{name} {D}: O = {ex['o2']} on E_2")
        check((W * E[2]).is_zero(), f"{name} {D}: W = 0 on E_2")
        m0 = ex["m0"]
        # (I + G - m0) E_3 = 0 exactly, scaled by 60 s^2 m0.den
        A = (G + I64 * (60 * s * s)) * E[3] * m0.denominator - E[3] * (60 * s * s * m0.numerator)
        check(A.is_zero(), f"{name} {D}: I + G = {m0} on E_3 (no constant part beyond m0)")
        O3, W3 = O * E[3], W * E[3]                                   # 960 * 60 s * (O|E3), same for W
        Lsc = 960 * 60 * s                                            # O_true|E3 = O3/Lsc
        o2sq, w2sq = scalar_on(O3 * O3, E[3]), scalar_on(W3 * W3, E[3])
        # (O3)^2 = Lsc^2 q E3_true; scalar_on multiplies by E[3] = 960 E3_true once more and returns Lsc^2 q
        check(o2sq is not None and o2sq / Lsc ** 2 == ex["O2"], f"{name} {D}: O^2 = {ex['O2']} on E_3")
        check(w2sq is not None and w2sq / Lsc ** 2 == ex["W2"], f"{name} {D}: W^2 = {ex['W2']} on E_3")
        check((O3 * W3 + W3 * O3).is_zero(), f"{name} {D}: {{O, W}} = 0 on E_3, so X^2 = c^2 O^2 - s^2 W^2 is scalar")
        check(Fr(TR(G3n * O), dG * 60 * s) == ex["trG3O"], f"{name} {D}: tr(G_3 O) = {ex['trG3O']}")
        check(TR(G3n * W) == 0, f"{name} {D}: tr(G_3 W) = 0")
        # per-vector upgrade: compressed to the carrier, O is scalar (tr(G3 O)/4) and W vanishes, so for EVERY real
        # source b in the P3 carrier <b, Kbar^-1 b> = |b|^2 R_3/4 (not only the carrier average)
        kap = ex["trG3O"] / 4
        check(kap.denominator == 1 and G3n * O * G3n == G3n * int(dG * 60 * s * kap),
              f"{name} {D}: G_3 O G_3 = {kap} G_3")
        check((G3n * W * G3n).is_zero(), f"{name} {D}: G_3 W G_3 = 0")
        Gw, Ow, Ww = G * w63, O * w63, W * w63
        pg, po, pw = ex["par"]
        check(Gw * 1 == w63 * (60 * s * s * pg) and Ow == w63 * (60 * s * po) and Ww == w63 * (60 * s * pw),
              f"{name} {D}: on w63, (G, O, W) = {ex['par']}")
        if D == orbit1[0]:
            FLOAT_MATS[name] = tuple(np.array(X.tolist(), dtype=float) / den
                                     for X, den in ((G, 60 * s * s), (O, 60 * s), (W, 60 * s)))
say("  Lemma 1 exact on 8 classes x 3 transports: E_2 scalars (g2, o2) = I (1, 2), Q (2/3, 1/3), P (1, 1/2); "
    "E_3: I+G = 2, 3/2, 2; O^2 = 4, 9/400, 0; W^2 = 0, -1/16, -1/4; {O,W} = 0; tr(G3 O) = 8, 0, 0")


def R5_float(name, c, r2):
    ex = EXPECT[name]
    return 4.0 / (16 + r2 * float(1 + ex["g2"] - ex["o2"] * c))


def R3_float(name, c, s_, r2):
    ex = EXPECT[name]
    a = 18 + r2 * float(ex["m0"])
    X2 = float(ex["O2"]) * c * c - float(ex["W2"]) * s_ * s_
    return (4 * a + r2 * float(ex["trG3O"]) * c) / (a * a - r2 * r2 * X2)


phi = (1 + 5 ** 0.5) / 2
r, theta = math.pi / math.e, 2 * math.pi / phi ** 2
r2 = r * r
Hf = np.array(NS["HB"], dtype=float)
G3f, G5f = np.array(NS["G3n"], dtype=float) / dG, np.array(NS["G5n"], dtype=float) / dG
zeta = np.exp(2j * math.pi / NT)
D0 = orbit1[0]
idx = np.array(NS["Hs"].dictionary_index(D0))
for name, T2, s in TRANSPORTS:
    Gm, Om, Wm = FLOAT_MATS[name]
    Tf = np.zeros((N, N))
    Tf[np.ix_(idx, idx)] = np.array(T2.tolist(), dtype=float) / s   # T pulled into code coordinates (Q104 `pull`)
    worst = 0.0
    for k in range(NT):
        psi = 2 * theta + 2 * math.pi * k / NT                       # psi_{-k}
        Kb = Hf + r2 * (np.eye(N) + Gm - math.cos(psi) * Om - 1j * math.sin(psi) * Wm)
        Ki = np.linalg.inv(Kb)
        r5, r3 = np.trace(G5f @ Ki).real, np.trace(G3f @ Ki).real
        c5, c3 = R5_float(name, math.cos(psi), r2), R3_float(name, math.cos(psi), math.sin(psi), r2)
        worst = max(worst, abs(r5 - c5) / c5, abs(r3 - c3) / c3)
        # mode-0 kernel of zeta^k T (unaveraged, pulled) equals mode -k kernel of T (the large-gauge identity)
        Tk = zeta ** k * Tf
        M0 = np.eye(N) + Tk.conj().T @ Tk - np.exp(2j * theta) * Tk - np.exp(-2j * theta) * Tk.conj().T
        Mk = np.eye(N) + Tf.T @ Tf - np.exp(1j * psi) * Tf - np.exp(-1j * psi) * Tf.T
        check(np.abs(M0 - Mk).max() < 1e-12, f"{name}, k={k}: M_(zeta^k T)(psi_0) = M_T(psi_-k)")
    check(worst < 1e-9, f"{name}: closed forms match direct 64x64 inverses at all 24 orbit elements (D0)")
    say(f"  {name}: closed forms vs direct inverses, max rel. error {worst:.1e} over the 24 orbit elements")

# ===================================================================== Part C: reality and phase lemmas (exact)
say("Part C - reality lemma and phase lemma (exact)")
c_, s_, rr = sp.symbols("c s rho", real=True)
for name in ("I", "Q", "P_sigma1"):
    ex = EXPECT[name]
    a = 18 + rr * sp.Rational(ex["m0"])
    R5 = 4 / (16 + rr * (1 + sp.Rational(ex["g2"]) - sp.Rational(ex["o2"]) * c_))
    R3 = (4 * a + rr * sp.Rational(ex["trG3O"]) * c_) / (a ** 2 - rr ** 2 * (sp.Rational(ex["O2"]) * c_ ** 2
                                                                          - sp.Rational(ex["W2"]) * s_ ** 2))
    check(sp.simplify(R3.subs(s_, -s_) - R3) == 0 and not R5.has(s_), f"{name}: R_5, R_3 even in sin(psi)")
    X2max = max(sp.Rational(ex["O2"]), -sp.Rational(ex["W2"]))      # max of c^2 O^2 - s^2 W^2 on c^2 + s^2 = 1
    den_min = sp.Poly(sp.expand(a ** 2 - rr ** 2 * X2max), rr)
    check(all(cf > 0 for cf in den_min.coeffs()), f"{name}: a^2 - r^4 X^2 >= {den_min.as_expr()} > 0 for rho > 0")
    dR5 = sp.diff(R5, c_)
    check(sp.simplify(dR5 - 4 * rr * sp.Rational(ex["o2"]) / (16 + rr * (1 + sp.Rational(ex["g2"])
                                                                           - sp.Rational(ex["o2"]) * c_)) ** 2) == 0
          and ex["o2"] > 0, f"{name}: dR_5/dc = 4 rho o2/pole^2 > 0 (R_5 strictly increasing in cos psi)")
    if name == "I":
        check(sp.simplify(R3 - 4 / (18 + rr * (2 - 2 * c_))) == 0, "I: R_3 = 4/(18 + r^2(2 - 2c)), increasing in c")
    else:
        u = sp.symbols("u", nonnegative=True)                          # u = sin^2 psi, c^2 = 1 - u
        R3u = sp.simplify(R3.subs(c_ ** 2, 1 - u).subs(s_ ** 2, u))
        check(not R3u.has(c_) and not R3u.has(s_), f"{name}: R_3 depends on psi only through sin^2 psi")
        dd = sp.simplify(sp.diff(R3u, u))
        num, den = sp.fraction(sp.together(dd))
        check(sp.Poly(sp.expand(num), rr).coeffs() and all(cf > 0 for cf in sp.Poly(sp.expand(num), rr).coeffs())
              and sp.expand(num).subs(rr, 0) == 0, f"{name}: dR_3/d(sin^2 psi) = {sp.factor(dd)} > 0 for rho > 0")
    say(f"  {name}: R_5 = {sp.simplify(R5)},  R_3 = {sp.simplify(R3)}")
# phase lemma.  psi_{-k}/(2 pi) = x_k = (3 - sqrt5) + k/24.
check(11449 < 5 * 2304 and 5 * 16 < 81, "107/48 < sqrt5 < 9/4 (exact integer comparison)")
check(sp.sqrt(5).is_rational is False, "sqrt5 is irrational")
# cos psi_{-k} = cos psi_{-k'} iff x_k - x_k' in Z (k = k' mod 24) or x_k + x_k' in Z (needs 2 sqrt5 in Q: impossible)
# sin^2 equal iff 2x_k -+ 2x_k' in Z: k = k' mod 12, or 4 sqrt5 in Q (impossible).
say("  phase lemma: the 24 values cos(psi_-k) are pairwise distinct; sin^2(psi_-k) = sin^2(psi_-k') iff k = k' mod 12")
say("  extremes (exact): x_6 = 9/4 - sqrt5 + 1 in (1, 1 + 1/48): cos max at k = 6, min at k = 18;"
    " |x_0 - 3/4| = |x_12 - 1/4| = 9/4 - sqrt5 < 1/48: |cos| min (sin^2 max) exactly at k in {0, 12}")

# ===================================================================== Part D: rigorous order of the 24 responses
say("Part D - rigorous (arb, 200 bits) order of the 24 static responses, r = pi/e, theta = 2 pi/phi^2")
ctx.prec = 200
PI, R2a = arb.pi(), (arb.pi() / arb(1).exp()) ** 2
TH = 2 * PI / ((1 + arb(5).sqrt()) / 2) ** 2
PSI = [2 * TH + PI * k / 12 for k in range(NT)]
COS, SIN = [p.cos() for p in PSI], [p.sin() for p in PSI]


def R5a(name, k):
    ex = EXPECT[name]
    return arb(4) / (16 + R2a * (1 + arb(ex["g2"].numerator) / ex["g2"].denominator
                                 - arb(ex["o2"].numerator) / ex["o2"].denominator * COS[k]))


def R3a(name, k):
    ex = EXPECT[name]
    q = lambda f: arb(f.numerator) / f.denominator  # noqa: E731
    a = 18 + R2a * q(ex["m0"])
    X2 = q(ex["O2"]) * COS[k] ** 2 - q(ex["W2"]) * SIN[k] ** 2
    return (4 * a + R2a * q(ex["trG3O"]) * COS[k]) / (a * a - R2a * R2a * X2)


def strict_order(vals):
    """indices sorted by value, descending; fails unless every comparison is decided (balls disjoint)."""
    order = sorted(range(len(vals)), key=lambda i: -float(vals[i].mid()))
    for i, j in zip(order, order[1:]):
        check(vals[i] > vals[j], f"strict separation of entries {i} > {j}")
    return order


def classes_order(vals, classes):
    """vals constant (rigorously overlapping-free comparison) on each class; classes strictly ordered."""
    reps = []
    for cl in classes:
        v0 = vals[cl[0]]
        for k in cl[1:]:
            check((vals[k] - v0).contains(0) and abs(float((vals[k] - v0).mid())) < 1e-50,
                  f"tie within class {cl}")
        reps.append(v0)
    o = strict_order(reps)
    return [classes[i] for i in o]


ORD_COS = strict_order(COS)
check(ORD_COS[0] == 6 and ORD_COS[-1] == 18, "cos(psi_-k): max at k = 6, min at k = 18")
check(ORD_COS.index(0) == 11 and ORD_COS.index(12) == 12, "the real pair {0, 12} is the median pair (12th, 13th)")
PAIRS = [[k, k + 12] for k in range(12)]
SIN2 = [x * x for x in SIN]
ORD_SIN2 = classes_order(SIN2, PAIRS)
check(ORD_SIN2[0] == [0, 12] and ORD_SIN2[-1] == [6, 18], "sin^2(psi_-k): max on {0, 12}, min on {6, 18}")
say(f"  cos order (desc) k = {ORD_COS}")
say(f"  sin^2 order (desc) pairs = {[tuple(p) for p in ORD_SIN2]}")
TABLE = {}
for name in ("I", "Q", "P_sigma1"):
    v5 = [R5a(name, k) for k in range(NT)]
    v3 = [R3a(name, k) for k in range(NT)]
    o5 = strict_order(v5)
    check(o5 == ORD_COS, f"{name}: P5 static response separates all 24, in the cos order")
    if name == "I":
        o3 = strict_order(v3)
        check(o3 == ORD_COS, "I: P3 static response separates all 24, in the cos order")
        top3, bot3 = [o3[0]], [o3[-1]]
    else:
        o3 = classes_order(v3, PAIRS)
        check(o3 == ORD_SIN2, f"{name}: P3 static response ties exactly k ~ k+12 and orders the 12 pairs by sin^2")
        top3, bot3 = o3[0], o3[-1]
    TABLE[name] = dict(v5=v5, v3=v3, top5=[o5[0]], bot5=[o5[-1]], top3=top3, bot3=bot3)
    say(f"  {name}: P5 argmax k = {o5[0]}, argmin k = {o5[-1]}, real T is rank {o5.index(0) + 1}/24;"
        f" P3 argmax {top3}, argmin {bot3}; R5(0) = {float(v5[0].mid()):.12f}, R5(6) = {float(v5[6].mid()):.12f},"
        f" R3(0) = {float(v3[0].mid()):.12f}, R3(6) = {float(v3[6].mid()):.12f}")
if NEG:
    check(TABLE["P_sigma1"]["top5"] == [0], "negative control: the static P5 response is maximal at the real T (k = 0)")

# ===================================================================== Part E: total response, free weight lam
say("Part E - total static response R_3 + lam R_5, lam = Delta^2 |h5|^2/|h3|^2 >= 0 (rigorous argmax path in lam)")
for name in ("I", "Q", "P_sigma1"):
    v5, v3 = TABLE[name]["v5"], TABLE[name]["v3"]
    top3 = TABLE[name]["top3"]
    if len(top3) == 1:
        cur = top3[0]
    else:                                                             # lam -> 0+: break the P3 tie by P5
        cur = max(top3, key=lambda k: float(v5[k].mid()))
        other = [k for k in top3 if k != cur][0]
        check(v5[cur] > v5[other], f"{name}: tie {top3} broken by P5 at lam -> 0+")
    path, lam = [(cur, "0+")], arb(0)
    while cur != TABLE[name]["top5"][0]:
        cands = []
        for j in range(NT):
            if v5[j] > v5[cur]:
                check(v3[cur] > v3[j], f"{name}: R3({cur}) > R3({j}) when R5({j}) > R5({cur})")
                cands.append(((v3[cur] - v3[j]) / (v5[j] - v5[cur]), j))
        cands.sort(key=lambda t: float(t[0].mid()))
        check(cands[0][0] < cands[1][0] if len(cands) > 1 else True, f"{name}: next threshold decided")
        check(cands[0][0] > lam, f"{name}: thresholds increase")
        lam, cur = cands[0]
        path.append((cur, float(lam.mid())))
        TABLE[name].setdefault("lam_arb", []).append(lam)
    if name == "I":
        check(path == [(6, "0+")], "I: argmax is iI (k = 6) for every lam >= 0")
    else:
        check(path[0][0] == 0, f"{name}: argmax is the real T (k = 0) for 0 < lam < lam_1")
        check([k for k, _ in path] == [0, 11, 1, 10, 2, 9, 3, 8, 4, 7, 5, 6],
              f"{name}: the path visits each k with cos(psi_-k) > 0 once, in the sin^2 order")
    TABLE[name]["path"] = path
    say(f"  {name}: argmax path (k, from lam) = {[(k, l if isinstance(l, str) else round(l, 9)) for k, l in path]}")
# the archived weight: Delta = delta_cl - delta_star (frozen inputs; Q56), so lam = Delta^2 |h5|^2/|h3|^2 and the
# source direction rho_h = |h5|/|h3| is the only free quantity (h_s depend on the cochain; Q56's stationary point has h = 0)
PHIa = (1 + arb(5).sqrt()) / 2
DELTA = arb(3) / 20 - 80 * PI / (1053 * PHIa)
check(abs(float(DELTA.mid()) - 0.002489189840420393) < 1e-15, "Delta = 3/20 - 80 pi/(1053 phi) = 0.0024891898404...")
AMP = {}
for name in ("Q", "P_sigma1"):
    lams = TABLE[name]["lam_arb"]
    amp = [(lm / DELTA ** 2).sqrt() for lm in lams]                   # |h5|/|h3| at each switch
    AMP[name] = amp
    say(f"  {name}: with the archived Delta, the switches sit at |h5|/|h3| = "
        f"{[round(float(a_.mid()), 4) for a_ in amp]}")
check(arb("16.6") < AMP["Q"][0] < arb("16.7") and arb("33.1") < AMP["P_sigma1"][0] < arb("33.2"),
      "record's T preferred iff |h5|/|h3| < 16.6.. (Q), 33.1.. (P_sigma1)")
check(arb("45") < AMP["Q"][-1] < arb("45.1") and arb("88.5") < AMP["P_sigma1"][-1] < arb("88.6"),
      "iT preferred iff |h5|/|h3| > 45.0.. (Q), 88.5.. (P_sigma1)")

# ===================================================================== Part F: parity line, mode 0
say("Part F - parity line (c's carrier): mode-0 parity mass of zeta^k T")
for name, f in (("I", lambda c: 2 - 2 * c), ("Q", lambda c: arb(1)), ("P_sigma1", lambda c: 2 + 2 * c)):
    vals = [R2a * f(COS[k]) for k in range(NT)]
    if name == "Q":
        check(all((v - R2a).contains(0) and abs(float((v - R2a).mid())) < 1e-50 for v in vals),
              "Q: parity mass r^2 at every k (the whole orbit tied: Q w63 = Q^T w63 = 0)")
    else:
        o = strict_order(vals)
        check(sorted(o) == list(range(NT)), f"{name}: parity mass separates all 24")
        say(f"  {name}: parity mass min at k = {o[-1]}, max at k = {o[0]}")

say(f"VERDICT: the static source separates every mu_24-orbit (P5 channel, all three T, every r > 0). Minimal static "
    f"energy: P5 alone prefers iT (Q104 orientation) for all three; P3 prefers the real pair for Q and P_sigma1, iI "
    f"for I. Total with the archived Delta: I -> iI for every source; Q, P_sigma1 -> the record's T iff "
    f"|h5|/|h3| < {float(AMP['Q'][0].mid()):.4f} (Q), {float(AMP['P_sigma1'][0].mid()):.4f} (P_sigma1); never "
    f"source-independently.")
say(f"s2.gate_a_static_mode_orbits: all {CHECKS[0]} checks passed in {time.time() - T0:.1f} s")
