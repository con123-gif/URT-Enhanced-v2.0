#!/usr/bin/env python3
"""s1 · P1.4h · OBSTRUCTION + CLASSIFICATION certificate: the remaining nonlinear constraints C10, C12, C13 (MAP_SPEC)
imposed on the Hopf finite set PC_4 & C & C11-Q60 (P1.4g), for the joined operator
    H_T = [[K_s, g T^dag], [g T, W]]   on   H8 (+) (charged sheets +-2, +-4 of C(2I)),   W = L_600 = 12 - A(C_phi),
with T a general A5 lift (P1.4e: T = sum_n lambda_n P_nF'P_h + mu_n P_nF'XP_h), K_s any source operator, g the coupling.

Parts
  0  re-execute P1.4g's certificate (s1.hopf_pc4_c_real_points: the 9 embedded polynomials, the 14 Krawczyk boxes, the
     4 exact pullback representatives) and build on its namespace.
  A  exact over Q, from the archived 2I (hopf_charged_carrier.py), independent of P1.4e's lift construction:
     the chi_4-isotypic projector E4 = (1/30) sum_g chi_4(g) Lreg(g) of C(2I) has rank 16, L E4 = 15 E4, and
     ker(L - 15) = im E4 exactly; it lies 4 + 4 + 4 + 4 on the charge sheets n = +-2, +-4 and nowhere else.
     Hence (Schur) EVERY A5-equivariant T: H8 -> C(2I) satisfies L T = 15 T.  A single-coset section delta_{n,i}
     (the joint eigenvector of Q55's local gauge group U(1)^12 on sheet n) is never in im E4: (L delta)(q_i) = 12 - 2cos(pi n/5).
  B  C10 (Schur relaxation keeps gauge covariance and both Ward orders), classified:
     B1 effective charges e_n = n + 12 c_n (A5-covariant integral matter shifts) are pairwise distinct mod 12 on n = +-2, +-4;
     B2 PC_4 restricted to any two sheets has only T = 0 (Groebner over Q(zeta_10), all 6 pairs; re-verifies P1.4f item 2);
     B3 at each of the 14 certified orbits the charge-|2| self-energy operator T^dag P_|2| T = (a2 P3 + b2 P5 + s2 S)/a has
        both eigenvalues strictly inside (0, 1): im T is not charge-graded (direct refutation, independent of B2);
     B4 the inert-source repair c_n = -n/12 (the unique A5-covariant one) is not a torus character (n/12 not in Z).
  C  C13 and C12: the per-channel Gram split; the charge-resolved residue weight omega_|2| = tr T^dag P_|2| T (native)
     takes exactly 6 distinct values on the 14 certified orbits; at the exact pullbacks it is 4 -+ 4 sqrt5/15 (a Galois pair).
No fitted or measured input, no random matrix.  delta* and delta_cl do not enter.  Exits non-zero on any failure.
"""
import contextlib
import io
import itertools
import runpy
import sys
import time
from fractions import Fraction
from pathlib import Path

import flint
import numpy as np
import sympy as sp

T0 = time.time()
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
P14G = ROOT / "claude_team/results/2026-12-07_s1_hopf_pc4_c_real_points/certificate.py"
ARCH = ROOT / "research_archive/2026-11-12_hopf_charged_carrier/hopf_charged_carrier.py"
NCHK = 0
FAILS = []


def check(cond, msg):
    global NCHK
    NCHK += 1
    print(("  ok    " if cond else "  FAIL  ") + msg, flush=True)
    if not cond:
        FAILS.append(msg)


# ---------------------------------------------------------------------------------------------- 0. anchor: P1.4g
print("0  re-execute P1.4g (s1.hopf_pc4_c_real_points) and build on its namespace")
with contextlib.redirect_stdout(io.StringIO()):
    G4 = runpy.run_path(str(P14G), run_name="s1_p14h_anchor")
check(not G4["FAILS"] and G4["NCHK"] == 12,
      f"P1.4g certificate re-executed in this run: {G4['NCHK']} checks, {len(G4['FAILS'])} failures (14 Krawczyk boxes, "
      f"9 embedded polynomials PC4_0..5, a, b, s; 4 exact pullback representatives)")
P, VARS, z, red = G4["P"], G4["VARS"], G4["z"], G4["red"]
CERT, compile_poly, evalp, tov, PSUB = G4["CERT"], G4["compile_poly"], G4["evalp"], G4["tov"], G4["PSUB"]
l2, ln2, l4, ln4, m2, mn2, m4, mn4 = VARS
TWO = {l2, ln2, m2, mn2}
FOUR = {l4, ln4, m4, mn4}

# ---------------------------------------------------------------------------------------------- A. E4 and L = 15
print("A  exact over Q: the chi_4-isotypic part of C(2I) is the L = 15 eigenspace, 4 per charged sheet")
with contextlib.redirect_stdout(io.StringIO()):
    DAT = runpy.run_path(str(ARCH))
Gf = np.asarray(DAT["G"], dtype=float)
multA = np.asarray(DAT["mult"], dtype=np.int64)
zi = [int(t) for t in DAT["zi"]]
N = 120
S5F = 5 ** 0.5
PHIF = (1 + S5F) / 2
CAND = {(0, 0): 0.0, (2, 0): 0.5, (-2, 0): -0.5, (4, 0): 1.0, (-4, 0): -1.0,
        (1, 1): PHIF / 2, (-1, -1): -PHIF / 2, (-1, 1): 1 / (2 * PHIF), (1, -1): -1 / (2 * PHIF)}


def exact_coord(x):                   # (a, b) <-> (a + b sqrt5)/4
    hits = [k for k, v in CAND.items() if abs(v - x) < 1e-9]
    assert len(hits) == 1, x
    return hits[0]


EX = [tuple(exact_coord(float(c)) for c in row) for row in Gf]


def zm5(x, y):
    return (x[0] * y[0] + 5 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def qprod(p, q):
    s = lambda *t: (sum(u[0] for u in t), sum(u[1] for u in t))
    n = lambda u: (-u[0], -u[1])
    a, b = p, q
    raw = (s(zm5(a[0], b[0]), n(zm5(a[1], b[1])), n(zm5(a[2], b[2])), n(zm5(a[3], b[3]))),
           s(zm5(a[0], b[1]), zm5(a[1], b[0]), zm5(a[2], b[3]), n(zm5(a[3], b[2]))),
           s(zm5(a[0], b[2]), zm5(a[2], b[0]), zm5(a[3], b[1]), n(zm5(a[1], b[3]))),
           s(zm5(a[0], b[3]), zm5(a[3], b[0]), zm5(a[1], b[2]), n(zm5(a[2], b[1]))))
    assert all(c[0] % 4 == 0 and c[1] % 4 == 0 for c in raw)
    return tuple((c[0] // 4, c[1] // 4) for c in raw)


IDX = {e: i for i, e in enumerate(EX)}
check(len(IDX) == N and all(IDX.get(qprod(EX[i], EX[j]), -1) == multA[i, j] for i in range(N) for j in range(N)),
      "the 120 archived icosians are distinct exact points of Z[sqrt5]/4 and the archived table is their quaternion "
      "product (14400 entries): G = 2I, exactly")
ONE = IDX[((4, 0), (0, 0), (0, 0), (0, 0))]
INV = [int(np.where(multA[q] == ONE)[0][0]) for q in range(N)]
z1 = zi[1]
check(EX[z1][0] == (1, 1) and zi[0] == ONE and len(set(zi)) == 10
      and all(multA[zi[k], z1] == zi[(k + 1) % 10] for k in range(10)),
      "archived zi = <z>: Re z = phi/2, the powers z^k in order, order 10 (the Hopf fibre generator of Q55)")
CHI_RE = {(4, 0): 4, (-4, 0): 4, (0, 0): 0, (2, 0): 1, (-2, 0): 1, (1, 1): -1, (-1, -1): -1, (-1, 1): -1, (1, -1): -1}
CHI4 = [CHI_RE[EX[q][0]] for q in range(N)]  # chi_4 of the image in A5, read off Re g = cos(theta/2)
check(sum(c * c for c in CHI4) == N and sum(CHI4) == 0
      and sorted(sum(1 for q in range(N) if CHI4[q] == v) for v in (4, 0, 1, -1)) == [2, 30, 40, 48],
      "chi_4(g) := 4, 0, 1, -1 for |Re g| = 1, 0, 1/2, {phi/2, 1/(2phi)} (A5 classes 1, 2, 3, 5+5; class sizes 2, 30, 40, 48 "
      "in 2I): sum chi_4^2 = 120 and sum chi_4 = 0, so chi_4 is an irreducible character of 2I (the A5 irrep 4, -1 trivial)")
N4 = np.array([[CHI4[multA[q, INV[r]]] for r in range(N)] for q in range(N)], dtype=np.int64)   # N4[q, r] = chi_4(q r^-1)
check((N4.dot(N4) == 30 * N4).all() and int(np.trace(N4)) == 480,
      "E4 = N4/30 with N4[q, r] = chi_4(q r^-1) is idempotent (N4^2 = 30 N4) of trace 16: the chi_4-isotypic projector of "
      "the left regular representation (rank 16 = 4 x 4)")
CPHI = [q for q in range(N) if EX[q][0] == (1, 1)]
Aright = np.zeros((N, N), dtype=np.int64)
for q in range(N):
    for c in CPHI:
        Aright[q, multA[q, c]] += 1
L600 = 12 * np.eye(N, dtype=np.int64) - Aright
check(len(CPHI) == 12 and (Aright == Aright.T).all() and (Aright.dot(N4) == -3 * N4).all(),
      "A = sum_{c in C_phi} R(c) (12 icosians with Re = phi/2) is symmetric and A E4 = -3 E4, i.e. L_600 E4 = 15 E4 exactly "
      "(the central character 12 chi_4(c)/4 = -3 of Q55)")
RK = flint.fmpz_mat([[int(x) for x in row] for row in (L600 - 15 * np.eye(N, dtype=np.int64))]).rank()
check(RK == N - 16, f"rank(L_600 - 15) = {RK} over Q: ker(L - 15) = im E4 exactly (dimension 16)")
TRK = []
for k in range(10):
    zk = zi[k]
    TRK.append(Fraction(int(sum(N4[multA[q, zk], q] for q in range(N))), 30))   # tr(E4 R(z^k)), (R(z^k) f)(q) = f(q z^k)
flint.ctx.prec = 128
ZA = flint.acb(flint.arb(1) / 5).exp_pi_i()       # zeta_10, rigorous
DIMS = []
for n in range(10):
    dn = sum((flint.acb(flint.arb(flint.fmpq(t.numerator, t.denominator))) * ZA ** ((n * k) % 10)
              for k, t in enumerate(TRK)), flint.acb(0)) / 10
    near = int(round(float(dn.real.mid())))
    DIMS.append(near if (abs(dn - near).upper() < 0.25) else None)
check(TRK == [Fraction(4 * CHI4[zi[k]]) for k in range(10)] and DIMS == [0, 0, 4, 0, 4, 0, 4, 0, 4, 0],
      "tr(E4 R(z^k)) = 4 chi_4(z^k) = 16, -4, -4, -4, -4, 16, -4, -4, -4, -4; inverting over the charges (arb), im E4 has "
      "dimension 4 on each sheet n = 2, 4, 6 = -4, 8 = -2 (f(qz) = zeta^-n f(q)) and 0 on the other six sheets")
check(set(CPHI) & set(zi) == {zi[1], zi[9]},
      "C_phi meets the fibre <z> in exactly {z, z^-1}: on the single-coset section delta_{n,i} (delta(q_i z^t) = zeta^{-nt}, "
      "the joint eigenvector of Q55's local U(1)^12 on sheet n) one has (L delta)(q_i) = 12 - zeta^n - zeta^-n")
DIAG = {n: 12 - 2 * flint.arb.cos_pi(flint.arb(n) / 5) for n in (2, -2, 4, -4)}
check(all((v - 15).abs_lower() > 1 for v in DIAG.values()),
      "(L delta_{n,i})(q_i) = 12 - 2cos(pi n/5) in {11.38.., 13.61..} != 15 for n = +-2, +-4 (|zeta^n + zeta^-n| <= 2 < 3): "
      "no delta_{n,i} lies in ker(L - 15) = im E4, for any of the 48 (sheet, vertex) pairs")

# ---------------------------------------------------------------------------------------------- B. C10
print("B  C10: gauge covariance of the joined operator (Schur relaxation, both Ward orders) on the finite set")
SHEET = (2, -2, 4, -4)
check(len({n % 12 for n in SHEET}) == 4 and all(Fraction(n, 12).denominator != 1 for n in SHEET),
      "B1: the sheet charges 2, -2, 4, -4 are pairwise distinct mod 12 (2, 10, 4, 8), so the effective charges "
      "e_n = n + 12 c_n (A5-covariant integral matter shifts, c_n in Z) are pairwise distinct; the inert-source repair "
      "c_n = -n/12 is not integral (n/12 not in Z): it is not a character of the compact torus U(1)^12")
SVAR = {2: (l2, m2), -2: (ln2, mn2), 4: (l4, m4), -4: (ln4, mn4)}
ZETA = sp.exp(sp.I * sp.pi / 5)
KF = sp.QQ.algebraic_field(ZETA)
check(sp.minimal_polynomial(ZETA, sp.Symbol("x")) == sp.Symbol("x")**4 - sp.Symbol("x")**3 + sp.Symbol("x")**2
      - sp.Symbol("x") + 1, "the embedded z is a root of Phi_10 = x^4 - x^3 + x^2 - x + 1; substituting z = exp(i pi/5)")
GBOK = []
for a_, b_ in itertools.combinations(SHEET, 2):
    keep = SVAR[a_] + SVAR[b_]
    zero = {v: 0 for v in VARS if v not in keep}
    eqs = [sp.expand(P[f"PC4_{i}"].xreplace(zero)).xreplace({z: ZETA}) for i in range(6)]
    eqs = [e for e in eqs if e != 0]
    GB = sp.groebner(eqs, *keep, order="grevlex", domain=KF)
    pw = {}
    for v in keep:
        pw[str(v)] = next((k for k in range(1, 9) if GB.reduce(v**k)[1] == 0), None)
    GBOK.append(all(k is not None for k in pw.values()))
    print(f"        sheets {a_:+d}, {b_:+d}: Groebner basis of {len(GB.exprs)} elements; least powers in the ideal {pw}")
check(all(GBOK) and len(GBOK) == 6,
      "B2: for each of the 6 pairs of charged sheets, PC_4 restricted to lifts supported on that pair has a power of every "
      "coordinate in its ideal: the only solution is T = 0 (re-verifies P1.4f item 2 from P1.4g's embedded PC_4)")


def split(e, keep):
    e = sp.expand(e)
    return sp.expand(sum((t for t in e.as_ordered_terms() if (t.free_symbols - {z}) <= keep), sp.Integer(0)))


PART = {}
for k in ("A", "B", "S"):
    PART[k + "2"], PART[k + "4"] = split(P[k], TWO), split(P[k], FOUR)
check(all(red(PART[k + "2"] + PART[k + "4"] - P[k]) == 0 for k in ("A", "B", "S")),
      "the Gram coefficients split with no cross terms: a = a2 + a4, b = b2 + b4, s = s2 + s4, a2, b2, s2 in the sheet "
      "+-2 coordinates only and a4, b4, s4 in the +-4 ones (sheets are orthogonal): Gram_count(P_|2| T)|_H8 = a2 P3 + b2 P5 + s2 S")
COMP = {k: compile_poly(v) for k, v in PART.items()}
COMPA = compile_poly(P["A"])
OBS = {}
for lab, c in CERT.items():
    v = tov(c["X"])
    a = evalp(COMPA, v)
    q = {k: evalp(COMP[k], v) for k in COMP}
    a2, b2, s2 = q["A2"].real, q["B2"].real, q["S2"].real
    rt = (((a2 - b2) / 2) ** 2 + 15 * s2 ** 2).sqrt()
    OBS[lab] = dict(a=a.real, a2=a2, b2=b2, s2=s2, nup=((a2 + b2) / 2 + rt) / a.real, num=((a2 + b2) / 2 - rt) / a.real,
                    om2=4 * (a2 + b2) / a.real, im=max(abs(q[k].imag).upper() for k in q))
check(all(o["im"] < 1e-30 for o in OBS.values()),
      "on every certified box the six channel coefficients a2, b2, s2, a4, b4, s4 enclose real values (C slice)")
check(all(o["num"] > 0 and o["nup"] < 1 for o in OBS.values()),
      "B3: at all 14 certified orbits, T^dag P_|2| T = (a2 P3 + b2 P5 + s2 S)/a (native, c = d/a) has eigenvalues "
      "nu_+- = [(a2 + b2)/2 +- sqrt(((a2 - b2)/2)^2 + 15 s2^2)]/a with 0 < nu_- < nu_+ < 1 (arb): not a projector, so im T "
      "is not even graded by |n|; C10 fails at each orbit for every charge assignment whose effective charges separate the "
      "|2| sheets from the |4| sheets, in particular for every integral A5-covariant one (B1)")
for lab, o in OBS.items():
    print(f"        {lab}: a = {float(o['a'].mid()):.10f}  nu_+ = {float(o['nup'].mid()):.10f}  nu_- = "
          f"{float(o['num'].mid()):.10f}  omega_|2| = {float(o['om2'].mid()):.12f}")

# ---------------------------------------------------------------------------------------------- C. C13 / C12 data
print("C  C13 / C12: the charge-resolved residue weight omega_|2| = tr T^dag P_|2| T on the certified orbits")
R5 = 1 + 2 * (z**2 - z**3)                               # sqrt5 in Q(zeta_10) (r^2 = 5, P1.4g Part A)
EXACT = []
for j, sb in enumerate(PSUB):
    vals = tuple(red(PART[k].xreplace(sb)) for k in ("A2", "B2", "S2"))
    EXACT.append(vals)
TARGET = {"+": (red(3 + sp.Rational(3, 5) * R5), red(3 - R5), 0), "-": (red(3 - sp.Rational(3, 5) * R5), red(3 + R5), 0)}
KIND = ["+" if all(red(x - y) == 0 for x, y in zip(e, TARGET["+"])) else
        "-" if all(red(x - y) == 0 for x, y in zip(e, TARGET["-"])) else "?" for e in EXACT]
check(sorted(KIND) == ["+", "+", "-", "-"],
      "exact, at the 4 pullback representatives (P1.4e, c = d/6): (a2, b2, s2) = (3 + 3 sqrt5/5, 3 - sqrt5, 0) on two orbits "
      "and the Galois conjugate (3 - 3 sqrt5/5, 3 + sqrt5, 0) on the other two; so omega_|2| = 4(a2 + b2)/6 = 4 - 4 sqrt5/15 "
      "resp. 4 + 4 sqrt5/15, and T^dag P_|2| T has eigenvalues {(5 + sqrt5)/10, (3 - sqrt5)/6} resp. {(5 - sqrt5)/10, (3 + sqrt5)/6}")
CLASSES = [["A1", "A2"], ["P1", "P3"], ["P2", "P4"], ["N1", "N2", "N3", "N4"], ["B1", "B2"], ["D1", "D2"]]
same = all(abs(OBS[c[0]]["om2"] - OBS[x]["om2"]).upper() < 1e-30 for c in CLASSES for x in c)
apart = all((OBS[c[0]]["om2"] - OBS[d[0]]["om2"]).abs_lower() > 1e-3 for i, c in enumerate(CLASSES) for d in CLASSES[i + 1:])
check(same and apart and sorted(x for c in CLASSES for x in c) == sorted(CERT),
      "omega_|2| takes exactly 6 distinct values on the 14 certified orbits (classes {A1,A2}, {P1,P3}, {P2,P4}, {N1..N4}, "
      "{B1,B2}, {D1,D2}; equal to 1e-30 within a class, separated by > 1e-3 between classes)")
w_p = 4 - 4 * flint.arb(5).sqrt() / 15
check(abs(OBS["P1"]["om2"] - w_p).upper() < 1e-30 and abs(OBS["P2"]["om2"] - (8 - w_p)).upper() < 1e-30,
      "the certified boxes P1 (and P3) carry omega_|2| = 4 - 4 sqrt5/15 and P2 (and P4) carry 4 + 4 sqrt5/15, matching the "
      "exact pullback values: even PC_all (the 20 pullbacks) leaves the charge-resolved residue two-valued")
check(all(8 - o["om2"] > 0.5 and o["om2"] > 0.5 for o in OBS.values()),
      "0 < omega_|2| < 8 at every certified orbit (omega_|4| = 8 - omega_|2| > 0): the charge-resolved residues on both "
      "channels are non-zero, so C13 (a non-zero residue) holds on every channel and cuts nothing")

if __name__ == "__main__":
    print()
    dt = time.time() - T0
    if FAILS:
        print(f"CERTIFICATE FAILED: {len(FAILS)} of {NCHK} checks ({dt:.1f} s)")
        sys.exit(1)
    print(f"OBSTRUCTION + CLASSIFICATION CERTIFIED ({NCHK} checks, {dt:.1f} s), exact over Q and Q(zeta_10) + arb:")
    print("(1) every A5 lift lands in ker(L - 15) = im E4 (16-dim, 4 per charged sheet); with C11-Q60 (T^dag T = P_h) the")
    print("    dressed source propagator [E - K_s - g^2 P_h/(E - 15)]^-1 and the whole joined spectrum are T-independent")
    print("    (proof in RESULT.md): C13 cannot cut PC_4 & C & C11-Q60, and C12 leaves g free;")
    print("(2) C10 with integral, A5-covariant gauge charges empties the set (B1 + B2, and directly at all 14 orbits by B3);")
    print("    it survives only with the fractional inert-source charge n/12 per site (not a torus character);")
    print("(3) the charge-resolved residue weight omega_|2| takes 6 distinct values on the 14 orbits, 2 on the 20 pullbacks.")
