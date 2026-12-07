#!/usr/bin/env python3
"""s1 · P1.4f · CLASSIFICATION + OBSTRUCTION certificate: which of the 20 product-compatible Hopf pullbacks respect the
Hopf fibration, and what C3 (charge matching under the fibre) does to the PC solutions.

Setting (P1.4a-e; check s1.hopf_general_lift_pc).  2I = the archived 120 icosians, <z> = the Hopf fibre (order 10),
faces = 2I/<w> (w of order 6), fof(q) = the face of q<w>.  T_g = R_gF'P_h (g in 2I/<w>) are the 20 pullbacks along
q -> fof(qg); P1.4e proved PC_all <=> T = 0 or T = T_g, and PC_4 has 2-dim families (farm: dim exactly 2).
Parts
  0  re-execute P1.4e's certificate in full (Parts A-G, 34 checks) and build on its namespace.
  H  fibre geometry of the 20 maps q -> fof(qg): the 12 Hopf fibres go to the 12 vertex stars under fof; the maps that send
     every fibre onto a vertex star are exactly g in N(<z>)<w> (10), and those that keep the star of the SAME base point are
     exactly g in <z><w> (5) = the per-sheet (mu = 0) lifts; the four Z5-orbits of pullbacks = the four <z>-orbits of faces.
  I  C3 on general lifts: an A5-commuting Z10 action on H8 intertwined with the fibre R_{z^k} (k != 0, 5 mod 10) confines
     a lift to at most 2 of the 4 charged sheets; every one of the 20 occupies all 4; and on every 2-sheet subspace PC_4
     (hence PC_all) has only T = 0 (Groebner bases + radical membership over Q(zeta_10)).
  J  C11-Q60 on general lifts: the Gram <Ty, Ty'> = a P3 + b P5 + s S exactly (no X part), so C11-Q60 <=> a = b = d/c, s = 0.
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

import numpy as np

T0 = time.time()
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
P14E = ROOT / "claude_team/results/2026-12-06_s1_hopf_general_lift_pc/certificate.py"
NCHK = 0
FAILS = []


def check(cond, msg):
    global NCHK
    NCHK += 1
    print(("  ok    " if cond else "  FAIL  ") + msg)
    if not cond:
        FAILS.append(msg)


# ---------------------------------------------------------------------------------------------- 0. P1.4e namespace
print("0  re-execute P1.4e's certificate (s1.hopf_general_lift_pc, Parts A-G) and build on its namespace")
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    E = runpy.run_path(str(P14E), run_name="s1_p14e_import")
check(E["NCHK"] == 34 and not E["FAILS"] and buf.getvalue().count("  ok    ") == 34,
      f"P1.4e certificate re-executed in this run: {E['NCHK']} checks, {len(E['FAILS'])} failures "
      f"(anchor, the 8-dim lift space, PC coordinates, the 20 pullbacks, Groebner completeness of PC_all)")
multA, fof, ziA, FREP, FPERM, ONE, N = (E[k] for k in ("multA", "fof", "ziA", "FREP", "FPERM", "ONE", "N"))
SOL, PERSHEET, KEYS, ORB, SH, SN = (E[k] for k in ("SOL", "PERSHEET", "KEYS", "ORB", "SH", "SN"))
ZC, ZT, LIFTS, show = (E[k] for k in ("ZC", "ZT", "LIFTS", "show"))
W6 = E["W6"]
INV = {g: int(np.where(multA[g] == ONE)[0][0]) for g in range(N)}

# ---------------------------------------------------------------------------------------------- H. fibre geometry
print("H  fibre geometry of the maps q -> fof(qg): Hopf fibres q<z>, vertex stars, base maps")
Z10 = [int(ziA[t]) for t in range(10)]
ZSET = set(Z10)


def fibre(q):
    return [int(multA[q, t]) for t in Z10]


STAR = {q: frozenset(int(fof[x]) for x in fibre(q)) for q in range(N)}
STARS = set(STAR.values())
check(len(STARS) == 12 and all(len(s) == 5 for s in STARS)
      and all(sum(f in s for s in STARS) == 3 for f in range(20))
      and all((STAR[q] == STAR[q2]) == (q2 in fibre(q)) for q in range(N) for q2 in range(N)),
      "fof maps the 12 Hopf fibres q<z> onto 12 distinct 5-face sets, one per fibre (the vertex stars of the 12 Hopf base "
      "points); every face lies in exactly 3 of them (a triangle has 3 vertices)")
NORM = [g for g in range(N) if {int(multA[multA[g, t], INV[g]]) for t in Z10} == ZSET]
check(len(NORM) == 20 and ZSET <= set(NORM),
      "the normaliser N(<z>) in 2I has order 20 (binary dihedral) and contains <z>; N(<z>)/<z> = Z2")


def coset_faces(S):                   # the faces g<w> with g in the set S
    return {int(fof[g]) for g in S}


ZW = {int(multA[a, b]) for a in Z10 for b in W6}
NW = {int(multA[a, b]) for a in NORM for b in W6}
SAME, ISSTAR = set(), set()
for f in range(20):
    g = FREP[f]
    img = {q: frozenset(int(fof[multA[x, g]]) for x in fibre(q)) for q in range(N)}
    if all(img[q] == STAR[q] for q in range(N)):
        SAME.add(f)
    if all(img[q] in STARS for q in range(N)):
        ISSTAR.add(f)
check(len(ZW) == 30 and len(NW) == 60 and coset_faces(ZW) == SAME and len(SAME) == 5,
      "q -> fof(qg) sends EVERY Hopf fibre onto the star of its OWN base point (fof(q<z>g) = fof(q<z>) for all q) iff "
      "g in <z><w> (30 elements, 5 cosets)")
check(coset_faces(NW) == ISSTAR and len(ISSTAR) == 10,
      "q -> fof(qg) sends every Hopf fibre onto SOME vertex star iff g in N(<z>)<w> (60 elements, 10 cosets)")
ANTI = all(STAR[int(multA[q, g])].isdisjoint(STAR[q]) and STAR[int(multA[multA[q, g], g])] == STAR[q]
           for g in NORM if g not in ZSET for q in range(N))
check(ANTI, "for g in N(<z>) \\ <z> the induced base map q<z> -> qg<z> is a fixed-point-free involution of the 12 base "
            "points that moves every star off itself (the antipodal map: the one non-identity A5-map of A5/C5, N(C5)/C5 = Z2)")
check(SAME == set(PERSHEET),
      "the 5 fibre-adapted pullbacks (g in <z><w>) are exactly P1.4e's per-sheet lifts (mu = 0, lambda_n = zeta^{na}); the "
      "5 antipodal ones (g in (N(<z>) \\ <z>)<w>) and the 10 others all have mu != 0")
ZORB = {frozenset(int(FPERM[t][f]) for t in Z10) for f in range(20)}
check(len(ZORB) == 4 and all(len(o) == 5 for o in ZORB)
      and {frozenset(KEYS[f] for f in o) for o in ZORB} == set(ORB),
      "the left <z>-action on faces has 4 orbits of 5, and they are exactly P1.4e's 4 free Z5-orbits of pullbacks "
      "(T_{zg} = R_z T_g, a fibre translate)")
KIND = {}
for o in ZORB:
    KIND[o] = "per-sheet (base map = id)" if o <= SAME else ("antipodal (base map = -1)" if o <= ISSTAR else "band")
check(sorted(KIND.values()) == ["antipodal (base map = -1)", "band", "band", "per-sheet (base map = id)"]
      and STAR[ONE] in ZORB,
      "orbit types: star(v0) = fof(<z>) [per-sheet], the antipodal star [antipodal], and two 5-face bands that are not stars")
for o in sorted(ZORB, key=lambda o: min(o)):
    f = next((f for f in sorted(o) if (SOL[f][2][0] == E["conj"](SOL[f][2][0])).all()), min(o))
    print(f"        {KIND[o]:28s} faces {sorted(o)}; rep {f}: lambda_2 = {show(SOL[f][2][0])}, mu_2 = {show(SOL[f][2][1])}")

# ---------------------------------------------------------------------------------------------- I. C3 on general lifts
print("I  C3 (charge matching under the fibre) on the general lifts")
PH, P3, P5, X = (E[k] for k in ("PH", "P3", "P5", "X"))
S = X.dot(P3) - P3.dot(X)
check((S.T == S).all() and (S.dot(S) == 15 * PH).all()
      and all((M[np.ix_(FPERM[g], FPERM[g])] == M).all() for g in range(N) for M in (P3, P5, X, S)),
      "S = XP3 - P3X is symmetric, S^2 = 15 P_h; P3, P5, X, S all commute with the A5 action on faces")
chi = [sum(PH[FPERM[g][f], f] for f in range(20)) for g in range(N)]
check(sum(c * c for c in chi) / Fraction(N) == 4 and all(c.denominator == 1 for c in map(Fraction, chi)),
      "<chi_H8, chi_H8> = 4 exactly (H8 = 4 + 4): dim End_A5(H8) = 4, so End_A5(H8) = span{P3, P5, X, S} = M_2(R) and "
      "End_A5(H8 x C) = M_2(C) acting on the multiplicity space")
FLAT = [m.reshape(-1) for m in (P3, P5, X, S)]
rk = 0
R = [list(map(Fraction, row)) for row in np.array(FLAT, dtype=object)]
for c in range(400):
    piv = next((i for i in range(rk, 4) if R[i][c] != 0), None)
    if piv is None:
        continue
    R[rk], R[piv] = R[piv], R[rk]
    for i in range(4):
        if i != rk and R[i][c] != 0:
            fac = R[i][c] / R[rk][c]
            R[i] = [R[i][j] - fac * R[rk][j] for j in range(400)]
    rk += 1
check(rk == 4, "P3, P5, X, S are linearly independent (exact rank 4)")
EIG = {}
for k in range(10):
    EIG[k] = [tuple(ZC[(-n * k) % 10]) for n in (2, -2, 4, -4)]
check(all(all((LIFTS[(i, n)][ZT[k]] == LIFTS[(i, n)].dot(E["ZM"][(-SN[n] * k) % 10].T)).all() for i in range(8) for n in SH)
          for k in range(10)),
      "R_{z^k} acts on the charge-n lifts by zeta^{-nk} (all k, all 8 basis lifts, n = +-2, +-4)")
check(all((len(set(EIG[k])) == 4) == (k not in (0, 5)) for k in range(10))
      and all(len(set(EIG[k])) == 1 and EIG[k][0] == tuple(ZC[0]) for k in (0, 5)),
      "on the four charged sheets n = +-2, +-4 the eigenvalues zeta^{-nk} of R_{z^k} are pairwise distinct iff k != 0, 5 "
      "(mod 10); for k = 0, 5 all equal 1 (R_{z^5} = R_{-1} is trivial on even sheets: no charge is seen)")
OCC = all(any(x != 0 for x in SOL[f][n][0]) or any(x != 0 for x in SOL[f][n][1]) for f in range(20) for n in SH)
check(OCC, "every one of the 20 pullbacks has (lambda_n, mu_n) != 0 on ALL four charged sheets n = +-2, +-4")
print("        Lemma (proof in RESULT.md): if T sigma(t) = R_{z^{kt}} T for an A5-commuting Z10 action sigma on H8 and")
print("        k != 0, 5, then sigma(1) x C = 1_4 (x) s with s in GL_2(C) of finite order (<= 2 eigenvalues), so T lands in")
print("        at most 2 of the 4 charged sheets.  With the line above and P1.4e item 4: C3 (any such reading) & PC_all => T = 0.")
import sympy as sp

zs = E["zs"]
ZETA = sp.exp(sp.I * sp.pi / 5)
KF = sp.QQ.algebraic_field(ZETA)
LAM, MU, PC4 = E["LAM"], E["MU"], E["PC4"]
NAME = {2: "2", 8: "-2", 4: "4", 6: "-4"}
TWO_OK = True
for pair in itertools.combinations(SH, 2):
    keep = [LAM[n] for n in pair] + [MU[n] for n in pair]
    zero = {v: 0 for n in SH if n not in pair for v in (LAM[n], MU[n])}
    F = [sp.expand(p.subs(zero).subs(zs, ZETA)) for p in PC4]
    F = [f for f in F if f != 0]
    gb = sp.groebner(F, *keep, order="grevlex", domain=KF)
    pw = []
    for v in keep:
        kk = next((kk for kk in range(1, 7) if gb.contains(v ** kk)), None)
        pw.append(kk)
    ok = all(kk is not None for kk in pw)
    TWO_OK = TWO_OK and ok
    print(f"        sheets {{{NAME[pair[0]]}, {NAME[pair[1]]}}}: PC_4 Groebner basis of {len(gb.exprs)}; "
          f"powers in the ideal {dict(zip(map(str, keep), pw))}")
check(TWO_OK, "on each of the 6 two-sheet subspaces (and so on every one-sheet subspace) a power of every coordinate lies "
              "in the PC_4 ideal: PC_4 there has ONLY T = 0.  So C3 (any reading above) & PC_4 => T = 0, and a fortiori & PC_all")

# ---------------------------------------------------------------------------------------------- J. C11-Q60 Gram on general lifts
print("J  C11-Q60 on the general lifts: the Gram as an A5-invariant form (exact; conj(lambda_n) written lambda_{-n} under C)")
zmul, conj, zexpr, red, tx, BAS = (E[k] for k in ("zmul", "conj", "zexpr", "red", "tx", "BAS"))
NEG = {2: 8, 8: 2, 4: 6, 6: 4}
GB = {}
for n in SH:
    Ls = [LIFTS[(i, n)] for i in range(8)]
    Xs = [tx(i, n) for i in range(8)]
    cL = [np.stack([conj(f[q]) for q in range(N)]) for f in Ls]
    cX = [np.stack([conj(f[q]) for q in range(N)]) for f in Xs]
    for nm, (A, B) in {"LL": (cL, Ls), "LX": (cL, Xs), "XL": (cX, Ls), "XX": (cX, Xs)}.items():
        GB[(n, nm)] = [[zmul(A[i], B[j]).sum(axis=0) * Fraction(1, 100) for j in range(8)] for i in range(8)]
GP = [[0] * 8 for _ in range(8)]
for n in SH:
    ln, mn, lc, mc = LAM[n], MU[n], LAM[NEG[n]], MU[NEG[n]]
    for i in range(8):
        for j in range(8):
            GP[i][j] += (lc * ln * zexpr(GB[(n, "LL")][i][j]) + lc * mn * zexpr(GB[(n, "LX")][i][j])
                         + mc * ln * zexpr(GB[(n, "XL")][i][j]) + mc * mn * zexpr(GB[(n, "XX")][i][j]))
Bm = np.array(BAS, dtype=object).T
MK = {nm: Bm.T.dot(K).dot(Bm) for nm, K in {"P3": P3, "P5": P5, "X": X, "S": S}.items()}
ca, cb, cx, cs = sp.symbols("ca cb cx cs")
EQS = [sp.expand(GP[i][j] - (ca * MK["P3"][i, j] + cb * MK["P5"][i, j] + cx * MK["X"][i, j] + cs * MK["S"][i, j]))
       for i in range(8) for j in range(8)]
SL = sp.solve(EQS, [ca, cb, cx, cs], dict=True)
DEC = len(SL) == 1 and all(red(sp.expand(e.subs(SL[0]))) == 0 for e in EQS)
COEF = {k: red(sp.expand(SL[0][k])) for k in (ca, cb, cx, cs)} if DEC else {}
check(DEC and COEF[cx] == 0,
      "Gram_count(T)|_H8 = a P3 + b P5 + s S exactly, with a, b, s bilinear in (lambda, mu) and (conj lambda, conj mu), "
      "and NO X part (identically): C11-Q60 (c Gram_count(T) = d Gram_count(faces)) <=> a = b = d/c and s = 0")
print(f"        a = {COEF[ca]}")
print(f"        b = {COEF[cb]}")
print(f"        s = {COEF[cs]}")
VAL = True
for f in range(20):
    sub = {}
    for n in SH:
        sub[LAM[n]] = zexpr(SOL[f][n][0])
        sub[MU[n]] = zexpr(SOL[f][n][1])
    VAL = VAL and red(COEF[ca].subs(sub)) == 6 and red(COEF[cb].subs(sub)) == 6 and red(COEF[cs].subs(sub)) == 0
check(VAL, "at all 20 pullbacks (where C holds) a = b = 6, s = 0: the decomposition reproduces P1.4e's c = d/6")

if __name__ == "__main__":
    print()
    dt = time.time() - T0
    if FAILS:
        print(f"CERTIFICATE FAILED: {len(FAILS)} of {NCHK} checks ({dt:.1f} s)")
        sys.exit(1)
    print(f"CLASSIFICATION + OBSTRUCTION CERTIFIED ({NCHK} checks, {dt:.1f} s), exact on the archived 2I/Q55 data:")
    print("(1) of the 20 PC_all pullbacks q -> fof(qg): 5 keep every Hopf fibre on its own vertex star (g in <z><w>) and")
    print("    these are exactly the per-sheet lifts; 5 more send fibres to the antipodal star (g in (N(<z>) \\ <z>)<w>);")
    print("    10 send fibres to non-star bands. The four Z5-orbits of pullbacks are the four <z>-orbits of faces;")
    print("(2) C3 as an A5-commuting Z10 on H8 intertwined with the fibre (k != 0, 5) confines T to <= 2 charged sheets;")
    print("    all 20 occupy all 4; on every 2-sheet subspace PC_4 has only T = 0: C3 & PC_4 => T = 0 (so C3 & PC_all too);")
    print("(3) the C11-Q60 Gram on general lifts is a P3 + b P5 + s S (no X part): C11-Q60 <=> a = b = d/c, s = 0.")
