#!/usr/bin/env python3
"""lead · review of s2.gate_a_c_obstruction (P2.3) — independent re-derivation of Lemma 1, Theorem 2's inputs and
Classification 3 (the line and crossing census on the base B = {1, 3, 5, X}).

Independent of the author's route:
  * Abar_D is assembled by expanding the Gram matrix, 240·Abar = 240·I − 2S − 2Sᵀ + Σ_g P_g XᵀX P_gᵀ, with
    S = cathedral_engine.histories.twirled_chronology_code(D) (the engine twirl), not the author's A240 loop;
  * own Walsh matrix and block compressions; characteristic polynomials by sympy (Berkowitz), not python-flint;
  * eigenvalue lines as sympy radicals; crossings, coincidences and proportionality decided by sympy simplification
    and minimal polynomials, separation by mpmath at 60 digits (no arb);
  * observed flags by the Krylov (v-relative minimal polynomial) criterion, not by g_i(B)v ≠ 0;
  * no s2 code is imported or run. The base orbits are Q65's (archived certificate, executed unmodified), and the
    carriers S3, S5 are s3's hidden-8 sources (hidden8.build), as in the reviewed result's Setting.
Run from this folder: python certificate.py   (exit 0 = all checks passed; prints what was re-derived)
"""
import contextlib, io, os, pathlib, runpy, sys, time
from itertools import combinations
from math import comb
import numpy as np
import sympy as sp
import mpmath as mp

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE.parent / "2026-12-04_s3_channel_resolved_susceptibility"))
from cathedral_engine import histories  # noqa: E402
import hidden8 as h8  # noqa: E402

mp.mp.dps = 60
T0 = time.time()
NCHK = 0


def check(cond, msg):
    global NCHK
    if not bool(cond):
        print("FAIL:", msg)
        sys.exit(1)
    NCHK += 1
    print("  ok", msg)


N = 64
CP = [np.array(p) for p in histories.a5_on_codes()]
check(len(CP) == 60, "60 rotations on the 64 codes")
Q2 = histories.Q2().astype(np.int64)
WAL = np.array([[(-1) ** bin(y & m).count("1") for m in range(N)] for y in range(N)], dtype=np.int64)
PC = [bin(m).count("1") for m in range(N)]
WK = {k: [m for m in range(N) if PC[m] == k] for k in range(7)}
HK = {k: 2 * k * (6 - k) for k in range(7)}


def abar240(D):
    idx = np.array(histories.dictionary_index(D))
    inv = np.empty(N, dtype=np.int64); inv[idx] = np.arange(N)
    X = Q2[np.ix_(inv, inv)]
    S = histories.twirled_chronology_code(D).astype(np.int64)
    XtX = X.T @ X
    T = sum(XtX[np.ix_(p, p)] for p in CP)
    return 240 * np.eye(N, dtype=np.int64) - 2 * S - 2 * S.T + T


# ---- Lemma 1 (all 768 classes)
classes = histories.a5_classes()
check(len(classes) == 768, "768 proper-A5 classes")
BLD = h8.build()
check(np.array_equal(abar240(h8.D0), np.array(BLD["A240"], dtype=np.int64)),
      "Gram-expanded engine twirl equals s3's abar240 on D0 (two constructions agree)")
Hrec = np.array(BLD["H"], dtype=np.int64)
Pi = {k: WAL[:, WK[k]] @ WAL[:, WK[k]].T for k in range(7)}          # 64·projector
check(all(np.array_equal(64 * Hrec @ Pi[k], HK[k] * 64 * Pi[k]) for k in range(7)) and
      np.array_equal(sum(Pi.values()), 64 * np.eye(N, dtype=np.int64)), "record's H = 2k(6−k) on own Walsh blocks")
ok = True
for D in classes:
    A = abar240(D)
    ok &= np.array_equal(A, A.T) and all(np.array_equal(Pi[k] @ A, A @ Pi[k]) for k in range(7))
check(ok, "every 240·Abar_D symmetric and commuting with all 7 Walsh projectors (hence with H)")
A0 = abar240(h8.D0)
check(min(np.linalg.eigvalsh(A0.astype(float))) > -1e-9, "Abar_D0 ⪰ 0 (numerical sanity; structural proof: twirled Gram)")

# ---- Q65 base orbits
cwd = os.getcwd(); os.chdir(ROOT)
try:
    with contextlib.redirect_stdout(io.StringIO()):
        g65 = runpy.run_path(str(ROOT / "research_archive/2026-11-13_q65_horizon_conditioned_selection/"
                                 "Q65_HORIZON_SELECTION_CERTIFICATE.py"))
except SystemExit as e:
    check(e.code in (0, None), f"Q65 certificate exited {e.code}")
finally:
    os.chdir(cwd)
ORB = {"1": sorted(g65["O1"]), "3": sorted(g65["O3"]), "5": sorted(g65["O5"]), "X": sorted(g65["X"])}
check(set(ORB["1"]) == set(histories.selected_orbit()["classes"]) and all(len(v) == 8 for v in ORB.values())
      and len(set().union(*map(set, ORB.values()))) == 32, "B = Q65's orbits 1, 3, 5, X (8 classes each, orbit 1 = bridge)")

x = sp.Symbol("x")
CARR = {6: [WAL[:, 63]], 2: [np.array(BLD["S5"])[:, j] for j in range(np.array(BLD["S5"]).shape[1])],
        3: [np.array(BLD["S3"])[:, j] for j in range(np.array(BLD["S3"]).shape[1])]}


def block(A, k):
    Wk = WAL[:, WK[k]]
    return sp.Matrix(Wk.T @ A @ Wk) / 64


def rel_minpoly(B, v):
    """Minimal polynomial of B relative to v (Krylov), monic in x."""
    vs = [v]
    while True:
        M = sp.Matrix.hstack(*vs, B * vs[-1])
        ns = M.nullspace()
        if ns:
            c = ns[0] / ns[0][-1]
            return sp.Poly(sum(c[i] * x ** i for i in range(len(c))), x)
        vs.append(B * vs[-1])


def lines(D):
    A = abar240(D)
    out, cps = {}, []
    for k in range(7):
        B = block(A, k)
        cp = B.charpoly(x)
        cps.append(tuple(cp.all_coeffs()))
        rels = []
        for v in CARR.get(k, []):
            cv = sp.Matrix(WAL[:, WK[k]].T @ v) / 64
            if any(cv):
                rels.append(rel_minpoly(B, cv))
        for f, e in sp.factor_list(cp.as_expr())[1]:
            fp = sp.Poly(f, x)
            assert fp.degree() <= 2, "factor of degree > 2"
            obs = any(sp.rem(r, fp).is_zero for r in rels)
            for r in sp.roots(fp, x).keys():
                lam = sp.radsimp(sp.nsimplify(r) / 240)
                key = (HK[k], sp.simplify(lam))
                match = [kk for kk in out if kk[0] == key[0] and sp.simplify(kk[1] - key[1]) == 0]
                kk = match[0] if match else key
                rec = out.setdefault(kk, {"m": 0, "obs": False})
                rec["m"] += e * (1 if fp.degree() == 1 else 1)
                rec["obs"] |= obs
    return out, tuple(cps)


def num(e):
    return mp.mpf(str(sp.N(e, 70)))


def census(L):
    keys = list(L)
    cross, prop = [], []
    for a, b in combinations(keys, 2):
        (h1, l1), (h2, l2) = a, b
        if (0, 0) not in (a, b) and sp.simplify(h1 * l2 - h2 * l1) == 0:
            prop.append((a, b))
        if h1 == h2 or sp.simplify(l1 - l2) == 0:
            continue
        cs = sp.radsimp((h2 - h1) / (l1 - l2))
        if num(cs) > 0:
            cross.append((cs, int(L[a]["obs"]) + int(L[b]["obs"]), a, b))
    vals = []
    for cs, *_ in sorted(cross, key=lambda t: num(t[0])):
        if vals and abs(num(vals[-1]) - num(cs)) < mp.mpf(10) ** -40:
            assert sp.minimal_polynomial(vals[-1] - cs, x) == x, "close values not equal"
            continue
        vals.append(cs)
    return cross, prop, vals


def has(vals, v):
    return any(abs(num(w) - num(v)) < mp.mpf(10) ** -40 and sp.minimal_polynomial(w - v, x) == x for w in vals)


EXP = {"1": (18, 38, (0, 14, 24), 36, 2, 48), "3": (18, 36, (2, 13, 21), 36, 0, 120),
       "5": (16, 27, (2, 11, 14), 27, 0, None), "X": (18, 43, (1, 14, 28), 39, 0, 48)}
s37, s29, s5 = sp.sqrt(37), sp.sqrt(29), sp.sqrt(5)
OBS = {"1": {(0, 1), (16, sp.Rational(4, 3)), (18, sp.Rational(33, 20)), (18, sp.Rational(27, 20))},
       "3": {(0, 1), (16, sp.Rational(21, 10)), (18, sp.Rational(3, 2) + s37 / 20), (18, sp.Rational(3, 2) - s37 / 20)},
       "5": {(0, 1), (16, sp.Rational(73, 30)), (18, sp.Rational(3, 2) + s37 / 20), (18, sp.Rational(3, 2) - s37 / 20)},
       "X": {(0, 1), (16, sp.Rational(47, 30)), (18, sp.Rational(3, 2) + s29 / 20), (18, sp.Rational(3, 2) - s29 / 20)}}
OO = {"3": [40 / (12 + s37), 40 / (12 - s37)], "5": [120 / (56 + 3 * s37), 120 / (56 - 3 * s37)], "X": [120 / (4 + 3 * s29)]}


def same_set(S, T):
    return len(S) == len(T) and all(any(a[0] == b[0] and sp.simplify(a[1] - b[1]) == 0 for b in T) for a in S)


RES = {}
for o, cl in ORB.items():
    t = time.time()
    data = [lines(D) for D in cl]
    check(len({d[1] for d in data}) == 1, f"orbit {o}: the 7 Walsh-block charpolys are equal on all 8 classes")
    L = data[0][0]
    check(sum(r["m"] for r in L.values()) == 64, f"orbit {o}: multiplicities sum to 64 (all factors of degree ≤ 2)")
    nl, ncr, typ, nval, nprop, kink = EXP[o]
    check(len(L) == nl, f"orbit {o}: {len(L)} distinct lines (h, λ)")
    check(all(num(l) >= 0 for _, l in L) and [k for k in L if num(k[1]) == 0] == [(0, 0)],
          f"orbit {o}: every slope λ ≥ 0; λ = 0 only on the constant line (0, 0)  [(M1) input]")
    obs = [k for k in L if L[k]["obs"]]
    check(same_set(obs, OBS[o]), f"orbit {o}: observed lines (Krylov criterion) = {sorted((h, str(l)) for h, l in obs)}")
    cross, prop, vals = census(L)
    t3 = tuple(sum(1 for c in cross if c[1] == j) for j in (2, 1, 0))
    check(len(cross) == ncr and t3 == typ, f"orbit {o}: {len(cross)} crossing pairs at c > 0, obs–obs/obs–dark/dark–dark = {t3}")
    check(len(vals) == nval, f"orbit {o}: {len(vals)} distinct crossing values")
    check(len(prop) == nprop, f"orbit {o}: {len(prop)} proportional pairs of non-zero lines")
    ks = [sp.Rational(h) / (1 - l) for h, l in L if num(l) < 1 and h > 0]
    km = min(ks, key=num) if ks else None
    check((km is None and kink is None) or (km is not None and kink is not None and sp.simplify(km - kink) == 0),
          f"orbit {o}: first gap kink min h/(1−λ) over λ < 1 = {km}")
    if o in OO:
        oo = [c[0] for c in cross if c[1] == 2]
        check(len(oo) == len(OO[o]) and all(has(oo, v) for v in OO[o]), f"orbit {o}: obs–obs crossings = {OO[o]}")
    RES[o] = (L, cross, prop, vals)
    print(f"     orbit {o}: {time.time() - t:.1f} s")

L1, cr1, pr1, v1 = RES["1"]
check(has(v1, sp.Rational(40, 3)) and has(v1, 48) and has(RES["X"][3], 48) and has(RES["3"][3], 120),
      "named values: 40/3 and 48 ∈ C_1, 48 ∈ C_X, 120 ∈ C_3")
co = [6 / (sp.Rational(1, 2) + s5 / 15), 6 / (sp.Rational(1, 2) - s5 / 15)]
check(all(sum(1 for c in cr1 if abs(num(c[0]) - num(v)) < mp.mpf(10) ** -40) == 2 for v in co),
      "orbit 1: exactly two values carry two pairs each, 6/(1/2 ± √5/15)  (38 pairs → 36 values)")
cX = [sp.Rational(60, 7), sp.Integer(60), 180 - 72 * s5, 180 + 72 * s5]
crX = RES["X"][1]
check(all(sum(1 for c in crX if abs(num(c[0]) - num(v)) < mp.mpf(10) ** -40) == 2 and
          all(c[1] == 0 for c in crX if abs(num(c[0]) - num(v)) < mp.mpf(10) ** -40) for v in cX),
      "orbit X: the 4 coincidences 60/7, 60, 180 ∓ 72√5 are dark–dark, two pairs each (43 → 39)")
need = [(18, sp.Rational(27, 20)), (16, sp.Rational(6, 5)), (18, sp.Rational(33, 20)), (16, sp.Rational(22, 15))]
check(all(any(k[0] == h and sp.simplify(k[1] - l) == 0 for k in L1) for h, l in need) and
      sp.Rational(27, 20) == sp.Rational(9, 8) * sp.Rational(6, 5) and sp.Rational(33, 20) == sp.Rational(9, 8) * sp.Rational(22, 15),
      "Observation 5: P3∓ = (9/8)(16 + 6c/5), (9/8)(16 + 22c/15), both dark Walsh-4 partners present on orbit 1")
print(f"ALL {NCHK} CHECKS PASSED ({time.time() - T0:.1f} s): Lemma 1 on 768 classes and Classification 3 on B "
      "re-derived independently (sympy/mpmath, Krylov observed flags, Gram-expanded engine twirl).")
